// GET /api/pending
//   Returns only a count and thread ids, never message text.
//   { pending: 2, threads: ["abc", "def"], hash: "...", updatedAt: "..." }
// This is what the Muse hook polls. It is a cheap public count, so the
// hook can check it with curl and no token. Message content stays in the
// private chat repo and is only read by Muse with the GitHub connector.
// Same env vars as api/chat.js: GITHUB_CHAT_PAT, CHAT_REPO, CHAT_BRANCH.

const CHAT_REPO = process.env.CHAT_REPO || "JunayedRafi/portfolio-chats";
const CHAT_BRANCH = process.env.CHAT_BRANCH || "main";

module.exports = async function handler(req, res) {
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Cache-Control", "no-store");
  if (!process.env.GITHUB_CHAT_PAT) {
    res.status(503);
    res.end(JSON.stringify({ pending: 0, threads: [], error: "chat_not_configured" }));
    return;
  }
  try {
    const url =
      "https://api.github.com/repos/" +
      CHAT_REPO +
      "/contents/threads/_pending.json?ref=" +
      encodeURIComponent(CHAT_BRANCH);
    const r = await fetch(url, {
      headers: {
        Accept: "application/vnd.github+json",
        Authorization: "Bearer " + process.env.GITHUB_CHAT_PAT,
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "junayedrafi-portfolio-chat",
      },
    });
    if (r.status === 404) {
      res.status(200);
      res.end(JSON.stringify({ pending: 0, threads: [], hash: "empty" }));
      return;
    }
    if (!r.ok) throw new Error("github failed: " + r.status);
    const j = await r.json();
    const data = JSON.parse(Buffer.from(j.content || "", "base64").toString("utf8"));
    const threads = Array.isArray(data.threads) ? data.threads : [];
    res.status(200);
    res.end(
      JSON.stringify({
        pending: threads.length,
        threads,
        hash: j.sha || "unknown",
        updatedAt: data.updatedAt || null,
      })
    );
  } catch (e) {
    res.status(500);
    res.end(JSON.stringify({ pending: 0, threads: [], error: "pending_failed" }));
  }
};
