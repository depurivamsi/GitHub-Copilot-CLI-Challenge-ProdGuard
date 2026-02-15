import typer
from prodguard.analyzer import analyze_input
from prodguard.docs import show_docs

app = typer.Typer(
    help="""
ProdGuard — Ask before you break production 🚨

Commands MUST be wrapped in double quotes.
Run `prodguard docs` for detailed usage.
"""
)

@app.command()
def analyze(
    target: str = typer.Argument(
        ...,
        help="Command or query to analyze (must be wrapped in quotes)"
    )
):
    analyze_input(target)

@app.command()
def docs():
    """
    Show ProdGuard documentation and usage examples
    """
    show_docs()

if __name__ == "__main__":
    app()