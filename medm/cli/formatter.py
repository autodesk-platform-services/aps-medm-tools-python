from rich.console import Console
from rich.table import Table

console = Console()

class CLIFormatter:
    @staticmethod
    def display_collections(data, raw=False):
        collections = data.get("data", {}).get("collections", {}).get("collections", [])
        
        if raw:
            for col in collections:
                print(col.get("id"))
            return

        table = Table(title="MEDM Collections")
        table.add_column("ID", style="cyan", no_wrap=True)
        table.add_column("Name", style="magenta")

        for col in collections:
            table.add_row(col.get("id"), col.get("name"))
        
        console.print(table)

    @staticmethod
    def display_projects(data, raw=False):
        projects = data.get("data", {}).get("projectsByCollectionId", {}).get("projects", [])
        
        if raw:
            for proj in projects:
                print(proj.get("id"))
            return

        table = Table(title="MEDM Projects")
        table.add_column("ID", style="cyan")
        table.add_column("Name", style="magenta")
        table.add_column("State", style="green")
        table.add_column("Has Children", style="yellow")

        for proj in projects:
            table.add_row(
                proj.get("id"),
                proj.get("name"),
                proj.get("state"),
                str(proj.get("hasChildren"))
            )
        
        console.print(table)

    @staticmethod
    def display_assets(data, raw=False):
        assets = data.get("data", {}).get("assetsByProjectId", {}).get("assets", [])
        
        if raw:
            for asset in assets:
                print(asset.get("id"))
            return

        table = Table(title="MEDM Assets")
        table.add_column("ID", style="cyan")
        table.add_column("Name", style="magenta")
        table.add_column("Type IDs", style="green")
        table.add_column("Components", style="yellow")

        for asset in assets:
            components = ", ".join([c.get("name") for c in asset.get("components", [])])
            asset_types = ", ".join(asset.get("assetTypeIds", []))
            table.add_row(
                asset.get("id"),
                asset.get("name"),
                asset_types,
                components
            )
        
        console.print(table)

    @staticmethod
    def print_help():
        console.print("""
[bold]MEDM CLI Tool[/bold]
Usage:
  medm getcollections [-raw]
  medm getprojects [<collection_id>] [-raw]
  medm getassets [<project_id>] [-raw]

Options:
  -raw    Output only the IDs (useful for scripting)

Piping:
  medm getcollections -raw | python main.py getprojects
        """)

    @staticmethod
    def print_error(message):
        console.print(f"[red]Error: {message}[/red]")

    @staticmethod
    def print_info(message):
        console.print(f"[yellow]{message}[/yellow]")
