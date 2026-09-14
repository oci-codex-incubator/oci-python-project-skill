import typer

app = typer.Typer(no_args_is_help=True)


@app.command()
def status() -> None:
    """Confirm the CLI is installed and callable."""
    typer.echo("ready")
