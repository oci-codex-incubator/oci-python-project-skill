import typer

app = typer.Typer(no_args_is_help=True)


@app.callback()
def main() -> None:
    """Operate __PROJECT_NAME__."""


@app.command()
def status() -> None:
    """Confirm the CLI is installed and callable."""
    typer.echo("ready")
