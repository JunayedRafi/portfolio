// POST /api/chat  { message, thread? }
//   Visitor message -> saved to the private chat repo on GitHub.
//   Returns { thread, status: "waiting" }. No reply is made here.
// GET /api/chat?thread=<id>
//   Returns the thread messages, including any reply Muse has written.
// The GitHub token lives only in Vercel env vars. It is never in this
// file, never in the browser, and never in the public site repo.
// Env vars needed in Vercel (set by Rafi, see .env.example):
//   GITHUB_CHAT_PAT   a fine-grained PAT, contents read+write, only for
//                     the private repo below. Never commit it.
//   CHAT_REPO         default JunayedRafi/portfolio-chats (private repo)
//   CHAT_BRANCH       default main

const CHAT_REPO = process.env.CHAT_REPO || "JunayedRafi/portfolio-chats";
const CHAT_BRANCH = process.env.CHAT_BRANCH || "main";

function ghHeaders() {
  return {
    Accept: "application/vnd.github+json",
    Authorization: "Bearer " + process.env.GITHUB_CHAT_PAT,
    "X-GitHub-Api-Version": "2022-11-28",
    "Content-Type": "application/json",
    "User-Agent": "junayedrafi-portfolio-chat",
  };
}

function ghUrl(path) {
  return (
    "https://api.github.com/repos/" +
    CHAT_REPO +
    "/contents/" +
    encodeURIComponent(path).replace(/%2F/g, "/") +
    "?ref=" +
    encodeURIComponent(CHAT_BRANCH)
  );
}

async function ghGet(path) {
  const r = await fetch(ghUrl(path), { headers: ghHeaders() });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error("github get failed: " + r.status);
  const j = await r.json();
  return {
    sha: j.sha,
    text: Buffer.from(j.content || "", "base64").toString("utf8"),
  };
}

async function ghPut(path, text, sha, message) {
  const body = {
    message,
    content: Buffer.from(text, "utf8").toString("base64"),
    branch: CHAT_BRANCH,
  };
  if (sha) body.sha = sha;
  const r = await fetch(ghUrl(path), {
    method: "PUT",
    headers: ghHeaders(),
    body: JSON.stringify(body),
  });
  if (!r.ok) throw new Error("github put failed: " + r.status);
}

function threadIdOk(id) {
  return typeof id === "string" && /^[A-Za-z0-9_-]{8,64}$/.test(id);
}

function newThreadId() {
  return (
    Date.now().toString(36) +
    "-" +
    Math.random().toString(36).slice(2, 10)
  );
}

function json(res, code, obj) {
  res.status(code);
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(obj));
}

module.exports = async function handler(req, res) {
  if (!process.env.GITHUB_CHAT_PAT) {
    return json(res, 503, {
      error: "chat_not_configured",
      note: "Chat is not connected yet. Email Rafi at junayedrafi8@gmail.com.",
    });
  }
  try {
    if (req.method === "POST") {
      const body = typeof req.body === "string" ? JSON.parse(req.body) : req.body || {};
      const text = String(body.message || "").trim();
      if (!text) return json(res, 400, { error: "empty_message" });
      if (text.length > 500)
        return json(res, 400, { error: "message_too_long", max: 500 });
      let thread = body.thread;
      if (thread && !threadIdOk(thread))
        return json(res, 400, { error: "bad_thread" });
      if (!thread) thread = newThreadId();

      const path = "threads/" + thread + ".json";
      const existing = await ghGet(path);
      let msgs = [];
      if (existing && existing.text) {
        try {
          msgs = JSON.parse(existing.text).messages || [];
        } catch (e) {
          msgs = [];
        }
      }
      if (msgs.filter((m) => m.role === "visitor").length >= 20)
        return json(res, 429, { error: "thread_full" });
      msgs.push({
        role: "visitor",
        text,
        at: new Date().toISOString(),
      });
      await ghPut(
        path,
        JSON.stringify({ thread, messages: msgs }, null, 2),
        existing ? existing.sha : null,
        "visitor message " + thread
      );

      // Mark the thread pending so the hook can see it with one fetch.
      const pendingPath = "threads/_pending.json";
      const pending = await ghGet(pendingPath);
      let list = [];
      if (pending && pending.text) {
        try {
          list = JSON.parse(pending.text).threads || [];
        } catch (e) {
          list = [];
        }
      }
      if (!list.includes(thread)) list.push(thread);
      await ghPut(
        pendingPath,
        JSON.stringify({ threads: list, updatedAt: new Date().toISOString() }, null, 2),
        pending ? pending.sha : null,
        "pending " + thread
      );

      return json(res, 200, {
        thread,
        status: "waiting",
        note: "Sent. Muse replies in a few minutes.",
      });
    }

    if (req.method === "GET") {
      const thread = req.query.thread;
      if (!thread || !threadIdOk(thread))
        return json(res, 400, { error: "bad_thread" });
      const existing = await ghGet("threads/" + thread + ".json");
      if (!existing) return json(res, 200, { thread, messages: [] });
      let msgs = [];
      try {
        msgs = JSON.parse(existing.text).messages || [];
      } catch (e) {
        msgs = [];
      }
      return json(res, 200, { thread, messages: msgs });
    }

    res.setHeader("Allow", "GET, POST");
    return json(res, 405, { error: "method_not_allowed" });
  } catch (e) {
    return json(res, 500, { error: "chat_failed", detail: String(e && e.message || e).slice(0, 120) });
  }
};
