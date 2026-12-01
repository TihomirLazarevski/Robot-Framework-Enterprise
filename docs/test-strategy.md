# Test strategy

Use deterministic seed data, integer prices in cents, isolated browser contexts and read-only database access. UI verifies visible behavior, API verifies contracts and negative responses, and database checks verify persistence and cross-layer consistency. Smoke tags select fast confidence checks. Failures remain visible in Robot output and CI exit codes. Pabot splits suites, not shared mutable sessions. Browser installation and container execution must be validated on the target environment before release.
