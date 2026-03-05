# DECISIONS.md

# Architectural Decision Records (ADR)

## ADR-001: Technology Stack
- **CLI Framework**: `typer` (modern, type-hinted, rich integration)
- **Formatting**: `rich` (standard for beautiful terminal output)
- **HTTP Client**: `httpx` (async support, modern API)
- **Serialization**: `pydantic` / `pandas` (efficiency for exports)
- **Package Manager**: `uv` (high performance)
