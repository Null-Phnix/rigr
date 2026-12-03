"""Tests for the rigr command line."""

from click.testing import CliRunner
from rigr.cli import main


def test_init_hint_names_a_command_that_works(tmp_path, monkeypatch):
    """The hint that `rigr init` prints must be a command the user can run."""
    monkeypatch.chdir(tmp_path)  # rigr init writes files, so run it in an empty folder
    result = CliRunner().invoke(main, ["init"])

    assert result.exit_code == 0
    assert "my_agent.run" in result.output
    assert "my_agent.py" not in result.output
