# BlueSky Web Test Automation

[![Test Runner](https://github.com/YOUR_USERNAME/WebTestAutomationPlaywright/actions/workflows/test_runner.yaml/badge.svg)](https://github.com/YOUR_USERNAME/WebTestAutomationPlaywright/actions/workflows/test_runner.yaml)

Playwright-based test automation for OrangeHRM (and similar web apps). Uses Page Object Model (POM), pytest, and CI with GitHub Actions.

## Prerequisites

- [Conda](https://docs.conda.io/) (Miniconda or Anaconda)
- Python 3.10+
- Docker (optional; for running OrangeHRM locally). You can also use the [public demo](https://opensource-demo.orangehrmlive.com) (Admin / admin123).

## Setup

1. **Create and use the conda environment `BlueSkyWebTestAutomation`**

   ```bash
   conda create -n BlueSkyWebTestAutomation python=3.11 -y
   conda activate BlueSkyWebTestAutomation
   pip install -r requirements.txt
   playwright install
   ```

   Or if the env already exists:

   ```bash
   conda activate BlueSkyWebTestAutomation
   pip install -r requirements.txt
   playwright install
   ```

2. **Configure environment**

   Copy `.env.example` to `.env` and set your values:

   ```bash
   cp .env.example .env
   ```

   Required for tests:

   - `BASE_URL` – application URL (e.g. `https://opensource-demo.orangehrmlive.com` or `http://localhost:8080`)
   - `HRMADMIN_USERNAME` – login username
   - `HRMADMIN_PASSWORD` – login password

3. **Start the application (optional)**

   Using Docker Compose (app + database):

   ```bash
   docker-compose up -d
   ```

   Or use the public demo without Docker.

## Running tests

Use the conda environment **BlueSkyWebTestAutomation** when running tests.

**Option A – activate env, then run:**

```bash
conda activate BlueSkyWebTestAutomation
pytest tests/ -v
```

**Option B – run without activating (from project root):**

```bash
conda run -n BlueSkyWebTestAutomation pytest tests/ -v
```

**Option C – use the run script (Unix/macOS):**

```bash
./run_tests.sh
```

**Run by marker (e.g. smoke only):**

```bash
conda activate BlueSkyWebTestAutomation
pytest tests/ -v -m smoke
pytest tests/ -v -m auth
pytest tests/ -v -m pim
```

**Run with trace on failure (for debugging):**

```bash
conda activate BlueSkyWebTestAutomation
pytest tests/ -v --tracing retain-on-failure
```

**Run with HTML report (pytest-html):**

```bash
conda activate BlueSkyWebTestAutomation
pytest tests/ -v --html=report.html --self-contained-html
```

Then open `report.html` in a browser. Or use the script:

```bash
./run_tests_with_report.sh
```

The report shows pass/fail summary, duration, and failure details. Use `--self-contained-html` so the report is a single file (no separate `assets/` folder).

Traces are written to `test-results/`. View with:

```bash
playwright show-trace test-results/.../trace.zip
```

## Test coverage

| Module        | Automated | Notes                    |
|---------------|-----------|--------------------------|
| Authentication| 6/6       | Login, validation, logout|
| PIM           | 6/8       | List, add, search, edit, delete |
| Leave         | 3/7       | List, apply form, apply with comment |
| Navigation    | 3/3       | PIM, Leave, Dashboard    |

Full test case checklist and RTM: [docs/orangehrm-test-cases.md](docs/orangehrm-test-cases.md).

## Project structure

- `tests/` – Playwright tests and `conftest.py` (fixtures: `base_url`, `logged_in_page`, trace on failure via CLI)
- `pages/` – Page objects (Login, Dashboard, PIM Employee List, PIM Add Employee, Leave List)
- `docs/` – Test case checklist and requirements traceability matrix
- `.env` – Local config (do not commit; use `.env.example` as reference)
- `.github/workflows/test_runner.yaml` – CI: runs tests on push/PR; generates and uploads pytest-html report; uploads test-results on failure
- `run_tests_with_report.sh` / `run_tests_with_report.bat` – run tests and generate `report.html`

Replace `YOUR_USERNAME` in the badge URL above with your GitHub username.
