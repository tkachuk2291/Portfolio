# Portfolio

Personal site of Anton Tkachuk, product-minded Python backend engineer — built on the same stack I work with: **Django + Django REST Framework** for the API and content admin, **React** for the page.

**Live:** https://server.tail637fbe.ts.net:8443/me/ · **API docs:** https://server.tail637fbe.ts.net:8443/me/api/docs/

## Architecture

```
browser ──► Nginx (web) ──► React build (Vite)
                 ├── /api/*    ──► gunicorn + Django/DRF (api) ──► SQLite
                 ├── /admin/*  ──► Django admin (content editing)
                 └── /static/* ──► Django static files (shared volume)
```

- `backend/` — Django project `config`, app `cv`:
  - models `Profile` with ordered `Metric`, `Experience`, `Product`, `Principle`;
  - read-only DRF endpoints: `GET /api/profile/` (everything the page needs in one request), `GET /api/products/`, `GET /api/experience/`;
  - OpenAPI schema and Swagger UI via drf-spectacular (`/api/schema/`, `/api/docs/`);
  - anonymous throttling, secure cookies behind the proxy, content seeded from `cv/fixtures/initial.json` on first start;
  - API tests: `python manage.py test cv`.
- `frontend/` — React 19 + Vite: fetches `/api/profile/` and renders the page; light and dark themes follow the system.

## Run

```
cp .env.example .env    # set the secret key, host, admin credentials
docker compose --env-file .env up -d --build
```

Nginx listens on `127.0.0.1:8098`; on the server Tailscale Funnel exposes it at `/me` (`SCRIPT_NAME=/me` makes Django build admin and static URLs under that prefix).

## Edit content

Open `/me/admin/`, sign in, and edit the profile: about, metrics, experience, products and principles are inline on one page. Changes appear on the site immediately.

## Develop

```
cd backend && python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate && .venv/bin/python manage.py seed && .venv/bin/python manage.py runserver
cd frontend && npm install && npm run dev     # proxies /me/api to :8000
```
