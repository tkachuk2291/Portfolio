# Portfolio

Personal link-in-bio page of Anton Tkachuk, Python backend developer: contacts, CV, live demos of my Telegram bots and Mini Apps, experience and stack. One static page, English and Ukrainian.

**Live:** https://server.tail637fbe.ts.net:8443/me/

## Run

```
docker compose -p portfolio up -d
```

Nginx serves `site/` on `127.0.0.1:8098`; Tailscale Funnel exposes it at `/me`.

## Edit

Two views share one data file:

- `site/data.js`: `CONTACT` (Telegram, email, GitHub, LinkedIn, CV link), `P` (projects: bot username, repo, badges, tags, description) and `J` (work experience).
- `site/index.html`: the modern page; its texts are in `T` (`en` and `uk`).
- `site/book.html`: the same story as an old tome with turning pages (`/me/book.html`); its texts are in `B`, spell names in `SPELL`.

Changes go live on reload (the folder is mounted read-only into the container).
