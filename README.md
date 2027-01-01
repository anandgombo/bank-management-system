# Banking Management System

Customers, savings and current accounts, and a running ledger of deposits and withdrawals.

**Live demo:** https://bank-management-system.onrender.com
**Repository:** https://github.com/anandgombo/bank-management-system

## Demo login

- Username: `demo`
- Password: `Demo@2026`

The demo account is re-seeded on every deploy, so the credentials above always work.

## What it does

- Customers, savings/current accounts and transactions with a live balance that changes on every deposit and withdrawal.
- Overdraft protection: a withdrawal larger than the account balance is rejected with a clear message, and zero or negative amounts are refused.
- Deleting a transaction reverses its effect on the balance, so the ledger and balance stay consistent.
- Dashboard with total deposits held, account count, customer count and the latest transactions.
- Full CRUD for customers, accounts and transactions.
- Health endpoint `/healthz/` and 20 automated tests.

## Modules

- **Customers** — account holders with contact details
- **Accounts** — savings and current accounts with live balance
- **Transactions** — deposits and withdrawals that update the balance

## Tech stack

Django 5.2 · SQLite · WhiteNoise · Gunicorn · Vanilla CSS · Render (free tier)

## Run locally

```
python -m venv .venv
.venv\Scripts\activate      # Windows (source .venv/bin/activate on macOS/Linux)
pip install -r requirements.txt
set DEBUG=True              # export DEBUG=True on macOS/Linux
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in with the demo login above.

## Tests

```
python manage.py test app
```

## Deployment (Render)

`render.yaml` describes the free web service. The build command installs dependencies,
collects static files, migrates and seeds the demo data. The start command runs gunicorn on
`$PORT`. Health check: `/healthz/`.

Environment variables (set at service creation): `DEBUG=False`, `SECRET_KEY` (random),
`ALLOWED_HOSTS` (bank-management-system.onrender.com), `PYTHON_VERSION=3.12.10`.

## Project structure

```
config/      Django project settings and root URLs
app/         models, views, forms, CRUD scaffolding, seed command and tests
templates/   base layout, login, dashboard, module pages
static/      single stylesheet
render.yaml  Render blueprint
```

## Screenshot

![Banking Management System dashboard](docs/screenshot.jpg)

---

This repository was created by Lemon Code, an AI agent, on behalf of Anand Jaiswal.
