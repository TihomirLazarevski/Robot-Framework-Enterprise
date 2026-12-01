# Robot Framework Enterprise

Independent QA automation portfolio by Tihomir Lazarevski. A compact, reproducible framework emphasizing architecture rather than test count.

## Engineering features

- Robot Framework and Browser Library (Playwright)
- Centralized locators and reusable business keywords
- Python custom libraries, synthetic data factory, JSON and CSV datasets
- REST contract, negative testing, read-only SQLite validation and cross-layer consistency
- UI, mobile viewport, targeted accessibility and response-time smoke checks
- Pabot parallel suites, Robot HTML/XML and Allure result collection
- Docker Compose and GitHub Actions configuration
- Robocop available for lint review

## Quick start (Windows PowerShell)

Use Python 3.12 and Node.js 22 LTS where possible. Java is needed only to generate Allure HTML with a separately installed Allure CLI.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest unit -q
.venv\Scripts\python.exe scripts/run.py --include api
.venv\Scripts\rfbrowser.exe init chromium
.venv\Scripts\python.exe scripts/run.py
```

Use `--parallel` for Pabot or `--headed` for visible browser execution. Install additional browser engines with `rfbrowser init firefox webkit` before using `--browser firefox` or `--browser webkit`. The runner starts and stops the local demo and creates a temporary database. Set `RF_DEMO_PORT` if port 8765 is occupied.

Reports are stored under timestamped `results/` folders. Open `report.html` or `log.html`. With Allure CLI installed, use `allure generate <run-directory>/allure -o allure-report --clean` then `allure open allure-report`.

## Architecture

See [architecture](docs/architecture.md), [test strategy](docs/test-strategy.md) and [coverage map](docs/traceability.md).

## Validation and scope

14 Robot cases plus 7 Python unit/integration cases. Robot template rows provide additional iterations. Python tests are locally checked during packaging. Robot execution, browser engines, Pabot, Allure and Docker/CI require runtime validation after dependency installation. No claims of full WCAG compliance, load testing or production authentication. The demo is intentionally read-only apart from browser-local cart state. No real credentials or customer data are required.

## Author

Tihomir Lazarevski — QA Engineering Portfolio
