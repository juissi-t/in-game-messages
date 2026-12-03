import pytest
from typer.testing import CliRunner

from in_game_messages.cli import app


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["send"],
        ["export"],
    ],
)
def test_help(monkeypatch, args):
    # The callbacks of the command groups require these even when showing help
    monkeypatch.setenv("PLANETS_API_KEY", "abcd")
    monkeypatch.setenv("PLANETS_GAME_ID", "1234")
    # Importing the app also checks that all messaging libraries can be imported
    result = CliRunner().invoke(app, [*args, "--help"])
    assert result.exit_code == 0
    assert "Usage:" in result.output
