# Vault CLI

Command-line interface for the Internet Archive Vault API v1.

## Installation

Ensure you have [uv](https://github.com/astral-sh/uv) installed, then:

```bash
git clone https://github.com/your-username/vault-cli.git
cd vault-cli
uv sync
```

## Configuration

The CLI requires an API key from your Internet Archive Vault account.

1. Create a `.env` file in the project root:
   ```bash
   cp .env.example .env
   ```
2. Edit `.env` and set your key:
   ```text
   VAULT_API_KEY=your_actual_api_key_here
   ```

Alternatively, you can set it as an environment variable in your shell:
```bash
export VAULT_API_KEY=your_actual_api_key_here
```

## Usage

### Verification
Test your connection and authentication:
```bash
uv run vault-cli debug
```

### Core Commands

| Command | Description |
|---------|-------------|
| `uv run vault-cli collections list` | List all Vault collections |
| `uv run vault-cli deposits list` | List recent deposits |
| `uv run vault-cli fixity list` | List fixity reports |
| `uv run vault-cli fixity detail <report_id>` | View details of a specific fixity report |
| `uv run vault-cli files list` | Browse files in Vault |

### Options
- `--limit` / `-l`: Limit the number of results.
- `--collection-id` / `-i`: Filter by collection ID.
- `--deposit-id` / `-d`: Filter by deposit ID.
- `--export <path>` / `-e`: Export data to a file.
- `--format <csv|md>` / `-f`: Set export format (defaults to `csv`).

**Example: Exporting collections to Markdown**
```bash
uv run vault-cli collections list --export collections.md --format md
```

**Example: Listing files in a collection**
```bash
uv run vault-cli files list --collection-id <id>
```

**Example: Viewing fixity report details**
```bash
uv run vault-cli fixity detail <report_id>
```

## Development

Run tests to verify the implementation:
```bash
uv run pytest
```
