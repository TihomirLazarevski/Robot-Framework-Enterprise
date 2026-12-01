# Architecture

```mermaid
flowchart TD
    T[Robot suites] --> K[Business keywords]
    K --> L[Locator resources]
    K --> B[Browser and RequestsLibrary]
    T --> P[Python custom libraries]
    P --> D[Read-only SQLite and data factories]
    B --> S[Local demo server]
    S --> D
    T --> R[Robot and Allure results]
```

The runner creates an isolated database per invocation. Browser tests use fresh contexts; API and database suites only read shared seeded data. Pabot can therefore distribute suites without shared mutations. Locators use stable test IDs. The demo binds to loopback and uses synthetic data only. Response time checks are smoke budgets, not load tests. Accessibility checks are targeted checks, not WCAG certification.
