---
phase: 1
plan: 1
wave: 1
depends_on: []
files_modified:
  - pyproject.toml
  - vault_cli/main.py
  - vault_cli/auth.py
  - .env.example
autonomous: true
user_setup:
  - service: Internet Archive Vault
    why: "API access"
    env_vars:
      - name: VAULT_API_KEY
        source: "Vault Dashboard -> Settings -> API Keys"

must_haves:
  truths:
    - "CLI can authenticate with Vault API"
    - "API Key can be provided via environment variable"
  artifacts:
    - "pyproject.toml exists with httpx and typer"
    - "vault_cli/auth.py handles header generation"
---

# Plan 1.1: Foundation & Auth

<objective>
Initialize the Python project structure using `uv` and implement the core authentication logic for the Vault API.

Purpose: Establishment of a working development environment and secure API access.
Output: Initialized project, auth module, and a connection test.
</objective>

<context>
Load for context:
- .gsd/SPEC.md
- .gsd/REQUIREMENTS.md
- https://vault.archive-it.org/api/v1/openapi.json
</context>

<tasks>

<task type="auto">
  <name>Initialize Project & Dependencies</name>
  <files>pyproject.toml, .env.example</files>
  <action>
    Run `uv init` to start the project.
    Add dependencies: `typer[all]`, `rich`, `httpx`, `pydantic-settings`.
    Create `.env.example` with `VAULT_API_KEY=your_key_here`.
    AVOID: Using `requests` because `httpx` is preferred for modern async-ready Python.
  </action>
  <verify>uv lock --check</verify>
  <done>pyproject.toml exists and lockfile is valid.</done>
</task>

<task type="auto">
  <name>Implement Auth Logic</name>
  <files>vault_cli/auth.py, vault_cli/main.py</files>
  <action>
    Implement a `VaultAuth` class or helper in `auth.py` that reads the API key from environment variables (using `pydantic-settings`) and provides the `X-API-Key` header.
    Create a basic `main.py` with a "ping" or "debug" command that calls `/api/v1/collections?limit=1` to verify the key.
  </action>
  <verify>uv run vault-cli debug  # Should return 200 or 401 depending on key validity</verify>
  <done>CLI can make an authenticated request to the Vault API.</done>
</task>

</tasks>

<verification>
After all tasks, verify:
- [ ] `uv run vault-cli --help` shows the command.
- [ ] `VAULT_API_KEY=test uv run vault-cli debug` attempts a request with `X-API-Key: test`.
</verification>

<success_criteria>
- [ ] Project initialized with modern tools.
- [ ] Auth header correctly implemented and verified.
</success_criteria>
