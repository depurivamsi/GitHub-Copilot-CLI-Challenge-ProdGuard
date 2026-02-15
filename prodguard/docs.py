from rich.console import Console
from rich.panel import Panel

console = Console()

def show_docs():
    console.print(
        Panel.fit(
            """
[bold cyan]ProdGuard — Production Safety CLI[/bold cyan]

ProdGuard helps you analyze commands, SQL queries, and infra changes
*before* you run them in production.

[bold]Why ProdGuard?[/bold]
• Prevent accidental data loss
• Catch dangerous commands early
• Get safer alternatives using GitHub Copilot CLI

[bold yellow]IMPORTANT: Quotes are required[/bold yellow]
Commands MUST be wrapped in double quotes so ProdGuard can analyze
the command exactly as written.

[bold green]Correct usage:[/bold green]
  prodguard analyze "rm -rf /var/log"
  prodguard analyze "chmod 777 /etc/passwd"
  prodguard analyze "DELETE FROM users;"

[bold red]Incorrect usage:[/bold red]
  prodguard analyze rm -rf /var/log

[bold]Pro tips:[/bold]
• Think of ProdGuard as your last check before prod
• If a command feels risky, run it through ProdGuard first
• Use it for shell, SQL, Terraform, Kubernetes, and more

[bold cyan]Built for the GitHub Copilot CLI Challenge 🚀[/bold cyan]
""",
            title="ProdGuard Docs",
            border_style="cyan"
        )
    )