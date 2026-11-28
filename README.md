# Personal Portfolio, relay version

Standalone site for Junayed Rafi, built from the Muse preview-homepage
export of 26 Nov 2026. Same design, content and photos. DDI Expo 2026
has exactly 4 photos. Seed Pen is in Events only, not in Projects or
Experience. No Contact section. Footer heading is Contact, no box, no
Inspired by or Made by lines. No phone number on this page.

## What the chat does

The Special Assistant widget is NOT hardcoded answers anymore.

1. Visitor types a message. The widget POSTs it to `/api/chat`.
2. That Vercel function saves it in the private repo
   `JunayedRafi/portfolio-chats`, file `threads/<thread>.json`, and
   adds the thread to `threads/_pending.json`.
3. A hook in Muse polls `GET /api/pending` with plain curl. That
   endpoint returns only a count and thread ids, never message text.
   No agent runs, no tokens burn, until the count changes.
4. On a change the hook wakes Muse. Muse reads the pending thread
   with the GitHub connector, writes a short reply (1 to 2 sentences,
   real facts only, off topic refused), and clears the thread from
   `_pending.json`.
5. The widget polls `GET /api/chat?thread=<id>` every 5 seconds
   for up to 60 minutes, and resumes polling on load and when the
   tab becomes visible again, so the reply shows without a refresh.

## Limits, read this first

- Replies take a few minutes, not seconds. Hook poll is every 30
  seconds, then Muse has to wake, read, reply and write back.
- Visitor messages are private ONLY if the chat repo is private and
  the token is a Vercel env var. If the chat repo were public, every
  visitor message would be public too. Do not make it public.
- If `GITHUB_CHAT_PAT` is not set in Vercel, the widget says chat is
  not connected yet and gives the email junayedrafi8@gmail.com.
- The widget polls for up to 60 minutes per message. After that the
  visitor has to send again or email Rafi.
- Messages are capped at 500 characters, 20 visitor messages per thread.
- No phone number is in this repo. Do not add one.

## Setup Rafi must do himself

1. Create a NEW private repo `JunayedRafi/portfolio-chats` on GitHub.
   Do not use the public `portfolio` repo for chats.
2. Create a fine-grained PAT at GitHub Settings, Developer settings,
   Personal access tokens, Fine-grained tokens. Only that repo,
   Contents read and write, nothing else. Copy the token once.
3. In Vercel, project `junayedrafi`, Settings, Environment Variables,
   add `GITHUB_CHAT_PAT` with that token, `CHAT_REPO` with
   `JunayedRafi/portfolio-chats`, and `CHAT_BRANCH` with `main`.
   Never put the token in chat, in a file, or in this repo.
4. Enable the Muse hook `portfolio-chat-relay` after the site is live.
   The hook script is in Muse at `~/hooks/scripts/portfolio-chat-relay.sh`.

## Files

- `index.html` : the whole portfolio, photos embedded as data URIs.
  Rebuild it from the Muse export with `python3 build.py`.
- `api/chat.js` : POST a visitor message, GET a thread with its reply.
- `api/pending.js` : GET only a pending count and thread ids.
- `build.py` : build helper, not deployed. It copies the export and
  swaps the hardcoded widget answers for the relay client.
- `.env.example` : env var names only, no real values.
- `vercel.json` : no framework, static site plus serverless functions.

## Deploy

Push this folder to `JunayedRafi/portfolio`, branch `main`, then
deploy the same folder to Vercel project `junayedrafi` with the CLI:

```
npx -y vercel@latest --scope junayedrafis-projects --prod
```

Run that from inside this folder. Do not deploy from the Muse
artifact, it cannot be exported. After deploy, test in order:
POST a message, check `/api/pending` shows 1, let Muse reply, then
check the widget shows the reply.
Git-connected 28 Nov 2026, Vercel deploys on push to main.
