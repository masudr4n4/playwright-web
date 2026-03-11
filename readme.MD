# BlueSky Web Test Automation

Playwright-based test automation for OrangeHRM (and similar web apps).

## Prerequisites

- Python 3.x
- Docker (for running OrangeHRM locally)

## Setup

1. **Create a virtual environment and install dependencies**

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   playwright install
   ```

2. **Configure environment**

   Copy `.env.example` to `.env` and set your values:

   ```bash
   cp .env.example .env
   ```

   Required for tests:

   - `BASE_URL` – application URL (e.g. `http://localhost:8080`)
   - `HRMADMIN_USERNAME` – login username
   - `HRMADMIN_PASSWORD` – login password

3. **Start the application (optional)**

   Using Docker Compose (app + database):

   ```bash
   docker-compose up -d
   ```

   Or run only the web container (e.g. with an existing DB):

   ```bash
   docker run -d --name ohrm-web -p 8080:80 ohrm-web
   ```

## Running tests

```bash
pytest tests/ -v
```

## Project structure

- `tests/` – Playwright tests and `conftest.py` (fixtures, BASE_URL from `.env`)
- `pages/` – Page objects (optional)
- `.env` – Local config (do not commit; use `.env.example` as reference)
