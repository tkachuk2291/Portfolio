# Portfolio

Personal link-in-bio page of Anton Tkachuk, Python backend developer: contacts, CV, live demos of my Telegram bots and Mini Apps, experience and stack. One static page, English and Ukrainian.

**Live:** https://server.tail637fbe.ts.net:8443/me/

## Run

```
docker compose -p portfolio up -d
```

Nginx serves `site/` on `127.0.0.1:8098`; Tailscale Funnel exposes it at `/me`.

## Edit

Everything lives in `site/index.html`:

- `CONTACT`: Telegram, email, GitHub, LinkedIn, CV link.
- `T`: interface texts in `en` and `uk`.
- `P`: projects (bot username, repo, badges, tags, description).
- `J`: work experience.

Changes go live on reload (the folder is mounted read-only into the container).
