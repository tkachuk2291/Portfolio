# Portfolio

Personal page of Anton Tkachuk, product-minded Python backend engineer: about, impact in numbers, experience, live products with links to try them, how I work, contacts and résumé.

**Live:** https://server.tail637fbe.ts.net:8443/me/

## Run

```
docker compose -p portfolio up -d
```

Nginx serves `site/` on `127.0.0.1:8098`; Tailscale Funnel exposes it at `/me`.

## Edit

Everything is in `site/index.html`:

- `C`: Telegram, email, GitHub, LinkedIn, résumé link.
- `EXP`: work experience.
- `PROD`: products (bot username, repo, site, description, how it's built, chips).
- About, Impact and How I work are plain HTML in the page.

Changes go live on reload (the folder is mounted read-only into the container). Light and dark themes follow the system setting.
