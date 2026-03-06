import os
import typer
import httpx
from typing import Optional
from rich.console import Console
from rich.table import Table
from .auth import settings, get_config_path, get_config_dir
from .api import VaultClient

app = typer.Typer(help="Internet Archive Vault CLI", no_args_is_help=True)
console = Console()

@app.command()
def debug():
    """Verify API connection and authentication."""
    with console.status("[bold green]Verifying connection...") as status:
        try:
            with VaultClient() as client:
                if not settings.vault_api_key or settings.vault_api_key == "your_api_key_here":
                    console.print("[yellow]Warning: VAULT_API_KEY not set or is default.[/yellow]")
                
                # Use collections list as a connectivity test
                data = client.get_collections(limit=1)
                console.print("[bold green]Connection successful![/bold green]")
                console.print(data)
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 401:
                console.print("[bold red]Authentication failed. Check your VAULT_API_KEY.[/bold red]")
            else:
                console.print(f"[bold red]HTTP error: {e.response.status_code}[/bold red]")
        except Exception as e:
            console.print(f"[bold red]Request failed: {e}[/bold red]")

@app.command()
def version():
    """Show version info."""
    console.print("Vault CLI v0.1.0")

@app.command()
def config(
    set_key: Optional[str] = typer.Option(None, "--set-key", help="Set the Vault API key"),
):
    """Manage Vault CLI configuration."""
    config_path = get_config_path()
    config_dir = get_config_dir()
    
    if set_key:
        os.makedirs(config_dir, exist_ok=True)
        with open(config_path, "w") as f:
            f.write(f"VAULT_API_KEY={set_key}\n")
        console.print(f"[bold green]API key saved to {config_path}[/bold green]")
        return

    console.print(f"\n[bold underline]Vault CLI Configuration[/bold underline]")
    console.print(f"Config File: [cyan]{config_path}[/cyan]")
    
    if os.path.exists(config_path):
        console.print("Status: [green]Config file exists[/green]")
    else:
        console.print("Status: [yellow]No global config file found[/yellow]")

    key_status = "[green]Set[/green]" if settings.vault_api_key and settings.vault_api_key != "your_api_key_here" else "[red]Not set (or default)[/red]"
    console.print(f"API Key: {key_status}")
    
    console.print(f"\nTo generate an API key, visit:")
    console.print("[blue]https://vault.archive-it.org/administration?sort=username&page=1[/blue]")
    
    console.print(f"\nTo set your API key, run:")
    console.print("[bold]vault-cli config --set-key YOUR_API_KEY[/bold]\n")

collections_app = typer.Typer(help="Manage collections")
app.add_typer(collections_app, name="collections")

@collections_app.command("list")
def list_collections(
    limit: Optional[int] = typer.Option(None, "--limit", "-l", help="Number of results to return"),
    cursor: Optional[str] = typer.Option(None, "--cursor", "-c", help="Pagination cursor"),
    export: Optional[str] = typer.Option(None, "--export", "-e", help="Export to file path"),
    format: str = typer.Option("csv", "--format", "-f", help="Export format (csv, md)"),
):
    """List all Vault collections."""
    try:
        with VaultClient() as client:
            with console.status("[bold blue]Fetching collections...") as status:
                data = client.get_collections(limit=limit, cursor=cursor)
            
            results = data.results
            
            if export:
                # Convert models to dicts for export helper
                export_data = [item.model_dump() for item in results]
                _export_data(export_data, export, format, ["collection_id", "collection_name", "file_count", "size"])
                console.print(f"[bold green]Exported to {export}[/bold green]")
                return

            table = Table(title="Vault Collections")
            table.add_column("ID", style="cyan")
            table.add_column("Name", style="magenta")
            table.add_column("File Count", justify="right")
            table.add_column("Size", justify="right")

            for item in results:
                table.add_row(
                    item.collection_id,
                    item.collection_name,
                    str(item.file_count),
                    f"{item.size / (1024**3):.2f} GB"
                )
            
            console.print(table)
            
            if data.next_cursor:
                console.print(f"\n[dim]Next cursor: {data.next_cursor}[/dim]")
                
    except Exception as e:
        console.print(f"[bold red]Error listing collections: {e}[/bold red]")

deposits_app = typer.Typer(help="Manage deposits")
app.add_typer(deposits_app, name="deposits")

@deposits_app.command("list")
def list_deposits(
    limit: Optional[int] = typer.Option(None, "--limit", "-l", help="Number of results to return"),
    cursor: Optional[str] = typer.Option(None, "--cursor", "-c", help="Pagination cursor"),
    export: Optional[str] = typer.Option(None, "--export", "-e", help="Export to file path"),
    format: str = typer.Option("csv", "--format", "-f", help="Export format (csv, md)"),
):
    """List all Vault deposits."""
    try:
        with VaultClient() as client:
            with console.status("[bold blue]Fetching deposits...") as status:
                data = client.get_deposits(limit=limit, cursor=cursor)
            
            results = data.results

            if export:
                export_data = [item.model_dump() for item in results]
                _export_data(export_data, export, format, ["deposit_id", "collection_name", "user", "state", "size"])
                console.print(f"[bold green]Exported to {export}[/bold green]")
                return

            table = Table(title="Vault Deposits")
            table.add_column("ID", style="cyan")
            table.add_column("Collection", style="magenta")
            table.add_column("User", style="green")
            table.add_column("State", style="yellow")
            table.add_column("Size", justify="right")

            for item in results:
                table.add_row(
                    item.deposit_id,
                    item.collection_name,
                    item.user,
                    item.state,
                    f"{item.size / (1024**2):.2f} MB"
                )
            
            console.print(table)
            
            if data.next_cursor:
                console.print(f"\n[dim]Next cursor: {data.next_cursor}[/dim]")
                
    except Exception as e:
        console.print(f"[bold red]Error listing deposits: {e}[/bold red]")

fixity_app = typer.Typer(help="Manage fixity reports")
app.add_typer(fixity_app, name="fixity")

@fixity_app.command("list")
def list_fixity(
    collection_id: Optional[str] = typer.Option(None, "--collection-id", "-i", help="Filter by collection ID"),
    limit: Optional[int] = typer.Option(None, "--limit", "-l", help="Number of results to return"),
    cursor: Optional[str] = typer.Option(None, "--cursor", "-c", help="Pagination cursor"),
    export: Optional[str] = typer.Option(None, "--export", "-e", help="Export to file path"),
    format: str = typer.Option("csv", "--format", "-f", help="Export format (csv, md)"),
):
    """List all Vault fixity reports."""
    try:
        with VaultClient() as client:
            with console.status("[bold blue]Fetching fixity reports...") as status:
                data = client.get_fixity_reports(collection_id=collection_id, limit=limit, cursor=cursor)
            
            results = data.results

            if export:
                export_data = [item.model_dump() for item in results]
                _export_data(export_data, export, format, ["report_id", "collection_name", "file_count", "error_count", "created_at"])
                console.print(f"[bold green]Exported to {export}[/bold green]")
                return

            table = Table(title="Vault Fixity Reports")
            table.add_column("ID", style="cyan")
            table.add_column("Collection", style="magenta")
            table.add_column("Files", justify="right")
            table.add_column("Errors", style="red", justify="right")
            table.add_column("Date", justify="right")

            for item in results:
                table.add_row(
                    item.report_id,
                    item.collection_name,
                    str(item.file_count),
                    str(item.error_count),
                    str(item.created_at)
                )
            
            console.print(table)
            
            if data.next_cursor:
                console.print(f"\n[dim]Next cursor: {data.next_cursor}[/dim]")
                
    except Exception as e:
        console.print(f"[bold red]Error listing fixity reports: {e}[/bold red]")

@fixity_app.command("detail")
def get_fixity_detail(
    report_id: str = typer.Argument(..., help="The ID of the fixity report to retrieve details for"),
    export: Optional[str] = typer.Option(None, "--export", "-e", help="Export file details to file path"),
    format: str = typer.Option("csv", "--format", "-f", help="Export format (csv, md)"),
):
    """Retrieve details of a given fixity report."""
    try:
        with VaultClient() as client:
            with console.status("[bold blue]Fetching fixity report details...") as status:
                data = client.get_fixity_report_detail(report_id)
            
            report = data.report
            
            # Print Summary
            console.print(f"\n[bold underline]Fixity Report: {report_id}[/bold underline]")
            console.print(f"Collection: [magenta]{report.collection_name}[/magenta] ({report.collection_id})")
            console.print(f"Generated At: {report.generated_at}")
            console.print(f"File Count: {report.file_count}")
            console.print(f"Total Size: {report.total_size / (1024**3):.2f} GB")
            
            outcomes = report.outcome_counts
            outcome_str = ", ".join([f"{k}: {v}" for k, v in outcomes.items()])
            console.print(f"Outcomes: [yellow]{outcome_str}[/yellow]\n")

            files = report.files
            
            # Prepare flattened data for table/export (handling multiple replicas per file)
            flattened_files = []
            for f in files:
                for check in f.replica_checks:
                    flattened_files.append({
                        "id": f.id,
                        "path": f.path,
                        "size": f.size,
                        "replica_id": check.replica_id,
                        "storage_backend": check.storage_backend,
                        "outcome": check.outcome,
                        "checked_at": str(check.checked_at)
                    })

            if export:
                _export_data(flattened_files, export, format, ["id", "path", "size", "replica_id", "storage_backend", "outcome", "checked_at"])
                console.print(f"[bold green]Exported file details to {export}[/bold green]")
                return

            table = Table(title="File Check Details")
            table.add_column("Path", style="magenta")
            table.add_column("Size", justify="right")
            table.add_column("Replica", style="cyan")
            table.add_column("Backend", style="green")
            table.add_column("Outcome", style="yellow")

            for item in flattened_files:
                table.add_row(
                    item["path"],
                    f"{item['size'] / (1024**2):.2f} MB",
                    item["replica_id"],
                    item["storage_backend"],
                    item["outcome"]
                )
            
            console.print(table)
                
    except Exception as e:
        console.print(f"[bold red]Error retrieving fixity details: {e}[/bold red]")

files_app = typer.Typer(help="Browse files")
app.add_typer(files_app, name="files")

@files_app.command("list")
def list_files(
    collection_id: Optional[str] = typer.Option(None, "--collection-id", "-i", help="Filter by collection ID"),
    deposit_id: Optional[str] = typer.Option(None, "--deposit-id", "-d", help="Filter by deposit ID"),
    limit: Optional[int] = typer.Option(None, "--limit", "-l", help="Number of results to return"),
    cursor: Optional[str] = typer.Option(None, "--cursor", "-c", help="Pagination cursor"),
    export: Optional[str] = typer.Option(None, "--export", "-e", help="Export to file path"),
    format: str = typer.Option("csv", "--format", "-f", help="Export format (csv, md)"),
):
    """List files stored in Vault."""
    try:
        with VaultClient() as client:
            with console.status("[bold blue]Fetching files...") as status:
                data = client.get_files(collection_id=collection_id, deposit_id=deposit_id, limit=limit, cursor=cursor)
            
            results = data.results

            if export:
                export_data = [item.model_dump() for item in results]
                _export_data(export_data, export, format, ["file_id", "path", "size", "type", "created_at"])
                console.print(f"[bold green]Exported to {export}[/bold green]")
                return

            table = Table(title="Vault Files")
            table.add_column("ID", style="cyan")
            table.add_column("Path", style="magenta")
            table.add_column("Size", justify="right")
            table.add_column("Type", style="green")
            table.add_column("Created At", justify="right")

            for item in results:
                table.add_row(
                    item.file_id,
                    item.path,
                    f"{item.size / (1024**2):.2f} MB" if item.type == "file" else "-",
                    item.type,
                    str(item.created_at)
                )
            
            console.print(table)
            
            if data.next_cursor:
                console.print(f"\n[dim]Next cursor: {data.next_cursor}[/dim]")
                
    except Exception as e:
        console.print(f"[bold red]Error listing files: {e}[/bold red]")

def _export_data(data: list, path: str, format: str, fields: list):
    import csv
    if format == "csv":
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(data)
    elif format == "md":
        with open(path, "w") as f:
            f.write(f"| {' | '.join(fields)} |\n")
            f.write(f"| {' | '.join(['---'] * len(fields))} |\n")
            for item in data:
                row = [str(item.get(field, "")) for field in fields]
                f.write(f"| {' | '.join(row)} |\n")
    else:
        raise ValueError(f"Unsupported format: {format}")

if __name__ == "__main__":
    app()
