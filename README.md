<h1 align="center">Robot Framework Enterprise</h1>

<p align="center">
  <strong>Enterprise-Oriented Test Automation Framework</strong>
</p>

<p align="center">
  UI • API • Database • Mobile • Accessibility • Data-Driven Testing
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-1.0.0-blue?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Robot_Framework-7.2.2-000000?style=for-the-badge&logo=robotframework"/>
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Playwright-Browser_Library-45BA4B?style=for-the-badge"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Sequential-14%2F14_Passed-brightgreen?style=flat-square"/>
  <img src="https://img.shields.io/badge/Parallel-14%2F14_Passed-brightgreen?style=flat-square"/>
  <img src="https://img.shields.io/badge/Reporting-Allure-orange?style=flat-square"/>
  <img src="https://img.shields.io/badge/Docker-Configured-2496ED?style=flat-square&logo=docker"/>
  <img src="https://img.shields.io/badge/CI%2FCD-Configured-2088FF?style=flat-square&logo=githubactions"/>
  <img src="https://img.shields.io/badge/Architecture-Modular-success?style=flat-square"/>
</p>

---

## Project Overview

**Robot Framework Enterprise** is an independent QA engineering portfolio project designed to demonstrate practical expertise in building scalable, maintainable and reusable test automation frameworks.

The project combines keyword-driven automation, browser automation, REST API testing, database validation, data-driven testing and parallel execution within a single modular architecture.

Rather than focusing on a large number of test cases, the framework emphasizes engineering quality, separation of responsibilities, reusable components, deterministic test data and reproducible execution.

A self-contained demonstration application provides a controlled testing environment without requiring external services, production credentials or customer data.

## Table of Contents

- [Engineering Objectives](#engineering-objectives)
- [Technology Stack](#technology-stack)
- [Framework Architecture](#framework-architecture)
- [Project Structure](#project-structure)
- [Core Engineering Features](#core-engineering-features)
- [Test Coverage](#test-coverage)
- [Verified Execution Results](#verified-execution-results)
- [Getting Started](#getting-started)
- [Test Execution](#test-execution)
- [Environment Configuration](#environment-configuration)
- [Parallel Execution](#parallel-execution)
- [Reporting](#reporting)
- [Code Quality](#code-quality)
- [Docker Integration](#docker-integration)
- [CI/CD Integration](#cicd-integration)
- [Test Strategy](#test-strategy)
- [Security and Test Isolation](#security-and-test-isolation)
- [Troubleshooting](#troubleshooting)
- [Scope and Limitations](#scope-and-limitations)
- [Documentation](#documentation)
- [Author](#author)

---

## Engineering Objectives

The framework was developed around the following quality engineering principles:

- Separation of test logic from technical implementation.
- Centralized locator management.
- Reusable business-level keywords.
- Independent and deterministic test scenarios.
- Environment-driven configuration.
- Cross-layer data consistency validation.
- Positive and negative test coverage.
- Data-driven execution using external datasets.
- Parallel execution readiness.
- Automated test reporting.
- Reproducible local and containerized environments.
- Continuous integration readiness.
- Minimal dependency on external systems.

The primary objective is to demonstrate how an automation framework can be structured for long-term maintainability and extension.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Robot Framework 7.2.2 | Keyword-driven test automation |
| Python | Custom libraries, utilities and execution orchestration |
| Browser Library 19.3.1 | Modern browser automation |
| Playwright | Browser interaction engine |
| RequestsLibrary 0.9.7 | REST API testing |
| SQLite | Controlled database validation |
| Pabot 4.1.1 | Parallel test execution |
| Allure Robot Framework 2.13.5 | Advanced reporting integration |
| Pytest 8.3.5 | Python unit and integration testing |
| Robocop 5.8.1 | Static analysis and linting |
| JSON | Structured test datasets |
| CSV | Tabular data-driven testing |
| Docker | Containerized execution |
| Docker Compose | Container orchestration |
| GitHub Actions | Continuous integration configuration |
| Git | Source control |

---

## Framework Architecture

The framework follows a layered architecture in which test scenarios are separated from implementation details.

```mermaid
flowchart TD
    A[Test Execution Runner] --> B[Robot Framework Test Suites]

    B --> C[UI Tests]
    B --> D[API Tests]
    B --> E[Database Tests]
    B --> F[Responsive and Accessibility Tests]

    C --> G[Reusable Business Keywords]
    D --> G
    E --> G
    F --> G

    G --> H[Centralized Locators]
    G --> I[Custom Python Libraries]
    G --> J[Environment Configuration]
    G --> K[Test Data and Factories]

    H --> L[Browser Library / Playwright]
    I --> M[REST API and SQLite]
    K --> M

    L --> N[Local Demo Application]
    M --> N

    B --> O[Robot HTML and XML Reports]
    B --> P[Allure Results]

    Q[Pabot Parallel Execution] --> B
    R[GitHub Actions and Docker] --> A
```

### Architectural Layers

| Layer | Responsibility |
|---|---|
| Test Suites | Define test scenarios and expected behavior |
| Business Keywords | Encapsulate reusable application workflows |
| Locator Layer | Centralize UI element definitions |
| Python Libraries | Implement custom validation and technical utilities |
| Configuration Layer | Manage environment-specific execution settings |
| Test Data Layer | Provide external datasets and synthetic test data |
| Execution Layer | Manage test execution and application lifecycle |
| Reporting Layer | Collect execution results and diagnostic information |
| Infrastructure Layer | Provide Docker and CI/CD configuration |

This separation allows test scenarios to remain readable while technical implementation details can evolve independently.

---

## Project Structure

```text
Robot-Framework-Enterprise/
│
├── .github/
│   └── workflows/          # CI/CD workflows
│
├── config/                 # Environment configuration
├── demo/                   # Self-contained demo application
├── docs/                   # Technical documentation
├── factories/              # Synthetic test data generation
├── libraries/              # Custom Python libraries
│
├── resources/
│   ├── keywords/           # Reusable business keywords
│   └── ...                 # Shared automation resources
│
├── scripts/
│   └── run.py              # Centralized execution runner
│
├── testdata/               # JSON and CSV datasets
│
├── tests/
│   ├── api/                # REST API test suites
│   ├── database/           # Database validation suites
│   └── ui/                 # UI and responsive test suites
│
├── unit/                   # Python unit and integration tests
├── results/                # Generated execution artifacts
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

Generated execution artifacts and temporary databases are excluded from version control.

---

## Core Engineering Features

### Keyword-Driven Automation

Test scenarios are expressed through readable Robot Framework keywords.

Reusable business keywords encapsulate technical interactions and reduce duplication across test suites.

This approach improves:

- Test readability.
- Maintainability.
- Reusability.
- Collaboration between technical and non-technical team members.
- Consistency across automation suites.

### Centralized Locator Management

UI element definitions are maintained separately from test scenarios.

The framework uses stable application attributes, including dedicated test identifiers, to reduce dependency on fragile DOM structures.

Benefits include:

- Reduced locator duplication.
- Simplified maintenance.
- Improved selector stability.
- Centralized UI updates.
- Better separation between test intent and implementation.

### Custom Python Libraries

Python libraries extend Robot Framework with additional technical capabilities.

The architecture supports custom utilities for:

- Database validation.
- Data transformation.
- Contract validation.
- Dataset processing.
- Reusable assertions.
- Synthetic test data generation.

### Data-Driven Testing

External JSON and CSV datasets allow multiple input combinations to be validated without duplicating test logic.

Supported scenarios include:

- Valid search values.
- Invalid search values.
- Empty search results.
- Expected response validation.
- Reusable dataset-based assertions.

### REST API Testing

The API layer demonstrates:

- HTTP status code validation.
- Response structure validation.
- Product catalog contract checks.
- Positive and negative scenarios.
- Resource-not-found handling.
- Search functionality validation.
- Response-time smoke checks.

### Database Testing

The database layer uses SQLite to demonstrate controlled backend validation.

Coverage includes:

- Database record contract validation.
- Persisted data verification.
- Read-only database assertions.
- API-to-database consistency checks.
- Temporary database lifecycle management.

### Cross-Layer Validation

The framework validates consistency between the API response and persisted database records.

This demonstrates an important quality engineering practice: verifying application behavior beyond the user interface.

### Responsive Testing

Mobile viewport checks validate selected layout behavior.

The current implementation includes horizontal overflow detection for the demonstration catalog.

### Accessibility Testing

Targeted accessibility assertions validate selected semantic requirements, including the association between a search input and its label.

These checks demonstrate accessibility awareness without claiming complete WCAG compliance.

### Response-Time Validation

API response-time assertions provide a lightweight performance smoke check.

This is intended to detect basic response-time regressions rather than replace dedicated load or stress testing.

---

## Test Coverage

The framework contains **14 Robot Framework test cases** and **7 Python unit/integration test cases**.

### Robot Framework Test Inventory

| ID | Test Scenario | Category |
|---|---|---|
| API-001 | Catalog Contract Is Valid | API Contract |
| API-002 | Search Returns Matching Product | Functional API |
| API-003 | Unknown Product Returns Not Found | Negative API |
| API-004 | Unknown Search Returns Empty List | Negative API |
| API-005 | JSON Search Dataset | Data-Driven |
| API-006 | CSV Search Dataset | Data-Driven |
| API-007 | Catalog Response Time Budget | Performance Smoke |
| DB-001 | Database Records Meet Contract | Database |
| DB-002 | API Matches Persisted Records | Cross-Layer |
| UI-001 | Catalog Lists All Products | UI Functional |
| UI-002 | Search Filters Catalog | UI Functional |
| UI-003 | Cart Counts Repeated Additions | UI Functional |
| MOB-001 | Mobile Catalog Has No Horizontal Overflow | Responsive |
| A11Y-001 | Search Input Has Associated Label | Accessibility |

### Coverage Distribution

| Category | Test Cases |
|---|---:|
| API and Data-Driven Testing | 7 |
| Database Testing | 2 |
| UI Functional Testing | 3 |
| Responsive Testing | 1 |
| Accessibility Testing | 1 |
| **Total Robot Framework Tests** | **14** |
| Python Unit and Integration Tests | 7 |
| **Total Defined Test Cases** | **21** |

Data-driven scenarios execute additional dataset iterations within their respective test cases.

---

## Verified Execution Results

The complete Robot Framework suite was successfully executed locally in both sequential and parallel modes.

### Sequential Execution

| Metric | Result |
|---|---|
| Total Tests | 14 |
| Passed | 14 |
| Failed | 0 |
| Success Rate | 100% |

### Parallel Execution

| Metric | Result |
|---|---|
| Total Tests | 14 |
| Passed | 14 |
| Failed | 0 |
| Skipped | 0 |
| Parallel Workers | 2 |
| Pabot Elapsed Time | 6.45 seconds |
| Success Rate | 100% |

### Verified Test Categories

| Category | Result |
|---|---|
| REST API Testing | PASS |
| Database Testing | PASS |
| Cross-Layer Validation | PASS |
| UI Functional Testing | PASS |
| Data-Driven Testing | PASS |
| Mobile Viewport Testing | PASS |
| Targeted Accessibility Check | PASS |
| Response-Time Smoke Check | PASS |
| Sequential Execution | PASS |
| Parallel Execution | PASS |
| Robot HTML/XML Reporting | PASS |
| Temporary Database Cleanup | PASS |

### Validation Environment

| Property | Value |
|---|---|
| Operating System | Windows 11 |
| Python | 3.13 |
| Robot Framework | 7.2.2 |
| Browser | Google Chrome |
| Automation Engine | Playwright |
| Parallel Execution | Pabot |
| Verification Date | December 1, 2026 |

These results represent verified historical local executions.

Python unit tests, complete Allure artifact validation, Robocop, additional browser engines and Docker/CI execution require separate verification.

---

## Getting Started

### Prerequisites

- Python 3.12 or compatible newer version.
- Node.js 22 LTS recommended.
- Git.
- Supported browser installation.
- Docker Desktop, optional.
- Java and Allure CLI, optional for Allure HTML reports.

### Clone the Repository

```bash
git clone https://github.com/TihomirLazarevski/Robot-Framework-Enterprise.git

cd Robot-Framework-Enterprise
```

### Windows Installation

```powershell
python -m venv .venv

.venv\Scripts\python.exe -m pip install --upgrade pip

.venv\Scripts\python.exe -m pip install -r requirements.txt

.venv\Scripts\rfbrowser.exe init chromium
```

### Linux and macOS Installation

```bash
python3 -m venv .venv

source .venv/bin/activate

python -m pip install --upgrade pip

python -m pip install -r requirements.txt

rfbrowser init chromium
```

Additional operating system dependencies may be required for Playwright browsers.

---

## Test Execution

The centralized execution runner manages the demonstration application, temporary database, environment variables and reporting configuration.

### Execute All Tests

```powershell
.venv\Scripts\python.exe scripts/run.py
```

### Execute API Tests

```powershell
.venv\Scripts\python.exe scripts/run.py --include api
```

### Execute Parallel Tests

```powershell
.venv\Scripts\python.exe scripts/run.py --parallel
```

### Execute Tests in Headed Mode

```powershell
.venv\Scripts\python.exe scripts/run.py --headed
```

### Execute Python Unit Tests

```powershell
.venv\Scripts\python.exe -m pytest unit -v
```

### Execute Python Tests with Compact Output

```powershell
.venv\Scripts\python.exe -m pytest unit -q
```

### Linux and macOS Execution

With the virtual environment activated:

```bash
python scripts/run.py
python scripts/run.py --parallel
python -m pytest unit -v
```

### Cross-Browser Configuration

The runner supports the following browser engines:

- Chromium
- Firefox
- WebKit

Install additional engines before execution:

```powershell
.venv\Scripts\rfbrowser.exe init firefox webkit
```

Execute with Firefox:

```powershell
.venv\Scripts\python.exe scripts/run.py --browser firefox
```

Execute with WebKit:

```powershell
.venv\Scripts\python.exe scripts/run.py --browser webkit
```

Additional browser engines are supported by configuration but are not included in the verified local execution results.

---

## Environment Configuration

Environment-specific settings are centralized in the configuration layer.

| Variable | Purpose | Default |
|---|---|---|
| BASE_URL | Application base URL | http://127.0.0.1:8765 |
| RF_DEMO_PORT | Local demonstration server port | 8765 |
| BROWSER | Browser engine | chromium |
| BROWSER_CHANNEL | Browser distribution channel | Environment-dependent |
| HEADLESS | Headless browser execution | true |
| DEMO_DB | SQLite database location | Temporary runner-managed database |
| CI | Continuous integration environment indicator | Environment-dependent |

### Custom Application Port

```powershell
$env:RF_DEMO_PORT = "8766"

.venv\Scripts\python.exe scripts/run.py
```

### Google Chrome Execution

```powershell
$env:BROWSER_CHANNEL = "chrome"

.venv\Scripts\python.exe scripts/run.py
```

On local Windows environments, the framework defaults to the installed Google Chrome channel when Chromium is selected and CI mode is not enabled.

In CI environments, the standard Playwright-managed browser configuration is retained unless explicitly overridden.

---

## Parallel Execution

The framework integrates Pabot for parallel suite execution.

```powershell
.venv\Scripts\python.exe scripts/run.py --parallel
```

The current configuration uses two parallel workers.

```mermaid
flowchart TD
    A[Execution Runner] --> B[Pabot Controller]

    B --> C[Worker 1]
    B --> D[Worker 2]

    C --> E[Test Suites]
    D --> F[Test Suites]

    E --> G[Shared Demo Application]
    F --> G

    E --> H[Worker Results]
    F --> I[Worker Results]

    H --> J[Merged Robot Report]
    I --> J
```

The runner propagates the active Python environment to child processes, ensuring that Pabot workers use the intended dependencies.

Parallel execution was successfully verified with all 14 Robot Framework tests passing.

---

## Reporting

### Robot Framework Native Reports

Every execution generates timestamped result directories.

```text
results/
└── YYYYMMDD-HHMMSS/
    ├── output.xml
    ├── log.html
    ├── report.html
    └── allure/
```

Parallel runs additionally generate Pabot worker artifacts.

| Artifact | Description |
|---|---|
| report.html | Execution summary |
| log.html | Detailed keyword execution logs |
| output.xml | Machine-readable Robot Framework results |
| allure/ | Allure result collection directory |
| pabot_results/ | Parallel worker execution artifacts |

### Allure Reporting

The framework includes an Allure listener integration.

With Allure CLI and Java installed, an HTML report can be generated using:

```bash
allure generate results/<run-directory>/allure -o allure-report --clean
```

Open the report:

```bash
allure open allure-report
```

Allure provides additional reporting capabilities such as test history, execution details and failure analysis when the relevant artifacts are available.

Complete Allure HTML report generation remains a separate validation step.

---

## Code Quality

The framework includes Robocop for static analysis of Robot Framework source files.

```powershell
.venv\Scripts\robocop.exe tests resources
```

Python tests validate selected framework components:

```powershell
.venv\Scripts\python.exe -m pytest unit -v
```

Python syntax validation:

```powershell
.venv\Scripts\python.exe -m compileall -q scripts demo libraries
```

### Engineering Standards

- Meaningful test and keyword names.
- Reusable automation components.
- Centralized configuration.
- Separation of test data and test logic.
- Controlled application lifecycle.
- Deterministic test environments.
- Explicit assertions.
- Minimal test duplication.
- Environment-independent execution design.

Local Robocop executable execution was restricted by Windows Application Control during validation. Lint verification should be performed in an authorized environment or through CI.

---

## Docker Integration

The repository includes Docker and Docker Compose configuration for reproducible execution.

### Build the Docker Image

```bash
docker build -t robot-framework-enterprise .
```

### Docker Compose

```bash
docker compose build

docker compose up --abort-on-container-exit
```

Containerization is intended to provide:

- Consistent runtime dependencies.
- Environment isolation.
- Repeatable execution.
- Reduced workstation-specific configuration.
- CI/CD compatibility.

Docker configuration is included. Successful container execution is not claimed until independently verified.

---

## CI/CD Integration

GitHub Actions workflows are included under:

```text
.github/workflows/
```

The continuous integration configuration supports the framework's automated validation workflow.

```mermaid
flowchart LR
    A[Git Push or Pull Request] --> B[GitHub Actions]
    B --> C[Environment Setup]
    C --> D[Dependency Installation]
    D --> E[Framework Validation]
    E --> F[Test Execution]
    F --> G[Test Results and Artifacts]
```

The intended CI/CD quality process includes:

- Dependency installation.
- Framework validation.
- Automated test execution.
- Test result collection.
- Code quality review.
- Reproducible execution environments.

The workflow configuration is available in the repository. CI execution status must be verified independently through GitHub Actions.

---

## Test Strategy

The test strategy combines multiple testing layers to demonstrate balanced quality engineering coverage.

### Functional Testing

Validates expected application behavior through API and browser interactions.

### Negative Testing

Verifies predictable behavior when invalid resources or search inputs are supplied.

### Contract Testing

Validates expected response and database record structures.

### Integration Testing

Checks consistency between application components and persisted data.

### Data-Driven Testing

Uses external datasets to increase scenario coverage while maintaining reusable test logic.

### Non-Functional Smoke Testing

Includes selected response-time, responsive layout and accessibility checks.

### Framework-Level Testing

Python unit and integration tests are provided to validate selected supporting framework components.

### Test Design Principles

- Prefer deterministic scenarios.
- Keep assertions meaningful.
- Avoid unnecessary dependencies between tests.
- Validate behavior at the appropriate testing layer.
- Use reusable components instead of duplicated implementation.
- Maintain readable test scenarios.
- Prioritize maintainability over test quantity.

---

## Security and Test Isolation

The framework uses a local demonstration application to provide a controlled and reproducible testing environment.

Security and isolation considerations include:

- No production credentials required.
- No real customer data required.
- No dependency on public demonstration websites.
- Local application binding to the loopback interface.
- Temporary database creation during execution.
- Explicit SQLite connection cleanup.
- Automatic demonstration server lifecycle management.
- Generated artifacts excluded from version control.
- Read-only database validation scenarios.
- Browser-local cart state.

The demonstration application is intended exclusively for local testing and educational portfolio purposes.

It is not designed or hardened for public production deployment.

---

## Troubleshooting

### Browser Executable Not Found

Initialize the required Playwright browser:

```powershell
.venv\Scripts\rfbrowser.exe init chromium
```

If an authorized Google Chrome installation is available:

```powershell
$env:BROWSER_CHANNEL = "chrome"

.venv\Scripts\python.exe scripts/run.py
```

### Python Libraries Not Found

Ensure that dependencies are installed into the correct virtual environment:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Always execute the framework using the intended Python interpreter.

### Port Already in Use

Configure an alternative local port:

```powershell
$env:RF_DEMO_PORT = "8766"

.venv\Scripts\python.exe scripts/run.py
```

### Parallel Execution Issues

Use the centralized runner rather than invoking Pabot through an unrelated global Python installation.

```powershell
.venv\Scripts\python.exe scripts/run.py --parallel
```

### Allure Report Generation Issues

Verify that:

- Allure result files have been generated.
- Java is available.
- Allure CLI is installed.
- The selected results directory is correct.

### Corporate Application Control

If an executable is blocked by organizational security policies, use an approved execution environment or request assistance from the relevant IT administrator.

Do not disable organizational security controls to execute the framework.

---

## Scope and Limitations

This project is intentionally compact and focused on demonstrating automation architecture.

The current scope does not claim:

- Complete production application coverage.
- Full WCAG accessibility compliance.
- Load, stress or endurance testing.
- Production authentication and authorization coverage.
- Comprehensive penetration testing.
- Verified execution across every supported browser.
- Independently verified Docker and CI execution.

These capabilities can be introduced as additional modules without changing the core architectural approach.

---

## Extensibility

The framework architecture provides a foundation for future extensions, including:

- Authentication and authorization scenarios.
- Advanced API schema validation.
- Additional database engines.
- Visual regression testing.
- Network interception and mocking.
- Expanded accessibility coverage.
- Distributed test execution.
- Dedicated performance testing.
- Test management system integration.
- Advanced CI/CD quality gates.

These are potential extension areas rather than claims of currently implemented functionality.

---

## Documentation

Additional technical documentation is available in the `docs/` directory.

Documentation covers:

- Framework architecture.
- Test strategy.
- Coverage mapping.
- Engineering design decisions.

The source code, test suites, reusable resources and execution configuration are intended to provide a practical reference for evaluating the framework's implementation.

---

## Engineering Competencies Demonstrated

This project demonstrates practical knowledge in:

| Competency | Implementation |
|---|---|
| Test Automation Architecture | Modular framework design |
| Robot Framework | Keyword-driven automation |
| Python Engineering | Custom libraries and execution orchestration |
| Browser Automation | Playwright Browser Library |
| API Testing | REST validation and negative scenarios |
| Database Testing | SQL and cross-layer validation |
| Test Data Management | JSON, CSV and synthetic data |
| Parallel Execution | Pabot worker orchestration |
| Test Reporting | Robot Framework and Allure integration |
| Quality Engineering | Maintainability and reusable design |
| DevOps | Docker and GitHub Actions configuration |
| Accessibility Awareness | Targeted semantic assertions |
| Responsive Testing | Mobile viewport validation |
| Environment Management | Configurable and isolated execution |

---

## Related Portfolio Projects

| Project | Description |
|---|---|
| [DataGuard-QA](https://github.com/TihomirLazarevski/DataGuard-QA) | Python-based database testing and validation framework |
| [Playwright-Enterprise](https://github.com/TihomirLazarevski/Playwright-Enterprise) | TypeScript-based modern test automation framework |
| [Robot-Framework-Enterprise](https://github.com/TihomirLazarevski/Robot-Framework-Enterprise) | Python and keyword-driven multi-layer automation framework |

Together, these projects demonstrate different approaches to modern quality engineering, automation architecture and software validation.

---

## Author

### Tihomir Lazarevski

**QA Engineer | Test Automation | AI Testing | API Security**

Quality engineering professional with extensive experience in manual and automated software testing, test framework development, API validation, database testing and cybersecurity.

Technical interests include:

- Quality Engineering
- Software Development Engineer in Test (SDET)
- Test Automation Architecture
- Python and TypeScript Automation
- API and Database Testing
- AI and LLM Testing
- Application Security
- Continuous Integration and Delivery

<p>
  <a href="https://github.com/TihomirLazarevski">
    <img src="https://img.shields.io/badge/GitHub-TihomirLazarevski-181717?style=for-the-badge&logo=github"/>
  </a>
</p>

---

<p align="center">
  <strong>Built with a Quality Engineering Mindset.</strong>
</p>

<p align="center">
  Architecture • Maintainability • Reliability • Reusability
</p>

<p align="center">
  © 2026 Tihomir Lazarevski
</p>
