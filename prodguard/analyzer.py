from rich.console import Console
from rich.panel import Panel
from prodguard.copilot import ask_copilot
from prodguard.prompts import BASE_PROD_RISK_PROMPT

console = Console()

def analyze_input(user_input: str):
    # Heuristic: user forgot quotes and only first token arrived
    if user_input in {"rm", "chmod", "delete", "select", "kubectl", "docker"}:
        console.print(
            Panel.fit(
                "[bold red]Invalid usage[/bold red]\n\n"
                "It looks like your command was not wrapped in quotes.\n\n"
                "✅ Correct usage:\n"
                "  prodguard analyze \"rm -rf /var/log\"\n\n"
                "ℹ️ Tip: Always wrap the entire command in double quotes.",
                title="ProdGuard Usage Error",
                border_style="red"
            )
        )
        raise typer.Exit(code=1)

    console.print("🧠 Asking Copilot to analyze production risk...\n", style="cyan")

    prompt = BASE_PROD_RISK_PROMPT.format(input=user_input)
    response = ask_copilot(prompt)

    console.print("🚨 ProdGuard Analysis", style="bold red")
    console.print(response)