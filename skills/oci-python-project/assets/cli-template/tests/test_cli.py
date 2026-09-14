from typer.testing import CliRunner

from __PROJECT_SLUG__.cli import app


def test_status() -> None:
    result = CliRunner().invoke(app, ["status"])
    assert result.exit_code == 0
    assert result.stdout.strip() == "ready"
