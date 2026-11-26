"""Build index.html for the relay site from the fresh Muse export.
Replaces only the hardcoded Special Assistant answers with a relay
client. Everything else (design, content, photos) is copied as is.
Run: python3 build.py   (from ~/workspace/portfolio-relay/)
This file is a build helper, not part of the deployed site.
"""
import re, pathlib

SRC = pathlib.Path.home() / "workspace/your_files/preview-homepage/preview-homepage.html"
DST = pathlib.Path(__file__).parent / "index.html"
s = SRC.read_text(encoding="utf-8", errors="ignore")

# 1. Greeting: say replies take a few minutes.
old_greet = "Hi, I am Rafi&rsquo;s Special Assistant. Ask me about Rafi, Doyel, his work, awards or events."
new_greet = "Hi, I am Rafi&rsquo;s Special Assistant. Ask me about Rafi, Doyel, his work, awards or events. I reply in a few minutes, not instantly."
assert old_greet in s, "greeting not found"
s = s.replace(old_greet, new_greet, 1)

# 2. Replace the hardcoded-answer IIFE with the relay client.
start_marker = "/* Special Assistant: answers only from facts on this page, kept to 1-2 sentences */"
end_marker = "/* Award photos follow the cursor */"
start = s.find(start_marker)
end = s.find(end_marker)
assert start > 0 and end > start, "SA script block not found"
relay = r"""/* Special Assistant: relay version. No hardcoded answers.
   Visitor message -> POST /api/chat -> saved in the private chat repo
   on GitHub -> a hook wakes Muse -> Muse writes the reply there ->
   this widget polls GET /api/chat?thread=... and shows the reply.
   No token and no phone number is in this file. */
(function(){
  var toggle = document.getElementById('saToggle');
  var panel = document.getElementById('saPanel');
  var closeBtn = document.getElementById('saClose');
  var form = document.getElementById('saForm');
  var input = document.getElementById('saInput');
  var msgs = document.getElementById('saMsgs');
  var thread = null;
  try { thread = localStorage.getItem('sa-thread') || null; } catch (e) {}
  var shown = 0;
  var pollTimer = null;
  var pollCount = 0;
  function setOpen(open){
    panel.classList.toggle('open', open);
    panel.setAttribute('aria-hidden', open ? 'false' : 'true');
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) setTimeout(function(){ input.focus(); }, 30);
  }
  toggle.addEventListener('click', function(){ setOpen(!panel.classList.contains('open')); });
  closeBtn.addEventListener('click', function(){ setOpen(false); toggle.focus(); });
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape' && panel.classList.contains('open')) setOpen(false);
  });
  function addMsg(text, who){
    var d = document.createElement('div');
    d.className = 'sa-msg ' + who;
    d.textContent = text;
    msgs.appendChild(d);
    msgs.scrollTop = msgs.scrollHeight;
  }
  function showReplies(list){
    for (var i = shown; i < list.length; i++) {
      if (list[i].role === 'assistant') addMsg(list[i].text, 'bot');
    }
    shown = list.length;
  }
  function poll(){
    if (!thread) return;
    pollCount++;
    if (pollCount > 40) { clearInterval(pollTimer); pollTimer = null; return; }
    fetch('/api/chat?thread=' + encodeURIComponent(thread))
      .then(function(r){ return r.json(); })
      .then(function(data){
        var list = data.messages || [];
        var hasReply = list.some(function(m){ return m.role === 'assistant'; });
        showReplies(list);
        if (hasReply && pollTimer) { clearInterval(pollTimer); pollTimer = null; }
      })
      .catch(function(){ /* keep polling, next try in 15s */ });
  }
  function startPoll(){
    if (pollTimer) return;
    pollCount = 0;
    pollTimer = setInterval(poll, 15000);
  }
  function ask(text){
    addMsg(text, 'user');
    addMsg('Sent. Muse replies in a few minutes, please keep this tab open.', 'bot');
    fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: text, thread: thread })
    })
      .then(function(r){ return r.json().then(function(d){ return { ok: r.ok, d: d }; }); })
      .then(function(out){
        if (!out.ok || !out.d.thread) {
          if (out.d && out.d.error === 'chat_not_configured') {
            addMsg('Chat is not connected yet. Email Rafi at junayedrafi8@gmail.com.', 'bot');
          } else {
            addMsg('Sorry, that message did not send. Try again in a minute.', 'bot');
          }
          return;
        }
        thread = out.d.thread;
        try { localStorage.setItem('sa-thread', thread); } catch (e) {}
        startPoll();
      })
      .catch(function(){
        addMsg('Sorry, that message did not send. Try again in a minute.', 'bot');
      });
  }
  form.addEventListener('submit', function(e){
    e.preventDefault();
    var v = input.value.trim();
    if (!v) return;
    if (v.length > 500) { addMsg('Please keep your message under 500 characters.', 'bot'); return; }
    input.value = '';
    ask(v);
  });
  document.querySelectorAll('.sa-chip').forEach(function(ch){
    ch.addEventListener('click', function(){ ask(ch.getAttribute('data-q')); });
  });
})();
"""
s = s[:start] + relay + s[end:]

# 3. Safety checks: no hardcoded answer strings, no phone, no token.
for bad in ["01614172277", "GITHUB_CHAT_PAT", "ghp_", "github_pat_",
            "Seed Pen is One Pen, One Plant, a plantable pen that started",
            "Rafi won 6 awards in 2025"]:
    assert bad not in s, "forbidden string in output: " + bad
assert "DDI Expo" in s and "Special Assistant" in s
assert s.count("Leave a message") == 0
DST.write_text(s, encoding="utf-8")
print("wrote", DST, len(s), "bytes")
