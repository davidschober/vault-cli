# SPEC.md — Project Specification

> **Status**: `FINALIZED`

## Vision
`vault-cli` is a command-line interface for interacting with the Internet Archive Vault API v1. It aims to provide a fast, beautiful, and efficient way for users to manage collections, deposits, and fixity reports.

## Goals
1. **Explore Vault Data** — List and view collections, deposits, and files.
2. **Verify Integrity** — Access and display fixity reports.
3. **Export Results** — Save output to CSV or Markdown for further analysis.
4. **Modern DX** — High-performance CLI using `uv`, `typer`, and `rich`.

## Non-Goals (Out of Scope)
- Management of non-Vault Internet Archive items.
- Complex administrative tasks (user management, etc.).
- Real-time data synchronization.

## Constraints
- Must use Vault API v1.
- Authentication via `X-API-Key`.
- Python 3.10+ requirement.

## Success Criteria
- [x] Initialized project with `uv`
- [x] Authentication logic implemented
- [ ] List collections and deposits
- [ ] View fixity reports
- [ ] Export data to CSV/Markdown

## Technical Requirements

| Requirement | Priority | Notes |
|-------------|----------|-------|
| API Key Support | Must-have | Implemented via env vars |
| Collections List | Must-have | CLI command for viewing collections |
| Deposits List | Must-have | CLI command for viewing deposits |
| Fixity Reports | Must-have | CLI command for fixity status |
| Data Export | Should-have | Support for CSV/Markdown formats |

---

*Last updated: 2026-03-05*
