import typer
from prodguard.analyzer import analyze_input

app = typer.Typer(help="ProdGuard — Ask before you break production 🚨")

@app.command()
def analyze(target: str):
    analyze_input(target)

if __name__ == "__main__":
    app()