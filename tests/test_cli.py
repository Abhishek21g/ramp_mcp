"""Tests for ramp_mcp CLI entrypoint."""

from __future__ import annotations

from unittest.mock import patch

from click.testing import CliRunner

from ramp_mcp import main, server


def test_main_help_lists_scopes():
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "scopes" in result.output
    assert "transactions:read" in result.output


def test_main_stdio_registers_tools_and_connects():
    runner = CliRunner()
    with (
        patch("ramp_mcp.ramp_client") as mock_client,
        patch.object(server, "add_tool") as mock_add_tool,
        patch.object(server, "run") as mock_run,
    ):
        result = runner.invoke(main, ["-s", "transactions:read,bills:read"])

    assert result.exit_code == 0
    mock_client.connect.assert_called_once_with(
        ["transactions:read", "bills:read"]
    )
    assert mock_add_tool.call_count >= 2
    mock_run.assert_called_once_with(transport="stdio")


def test_main_adds_spend_export_when_all_read_scopes_present():
    runner = CliRunner()
    scopes = "transactions:read,reimbursements:read,bills:read"
    with (
        patch("ramp_mcp.ramp_client"),
        patch.object(server, "add_tool") as mock_add_tool,
        patch.object(server, "run"),
    ):
        runner.invoke(main, ["-s", scopes])

    registered = [call.args[0].__name__ for call in mock_add_tool.call_args_list]
    assert "load_spend_export" in registered


def test_main_ignores_unknown_scopes():
    runner = CliRunner()
    with (
        patch("ramp_mcp.ramp_client") as mock_client,
        patch.object(server, "add_tool"),
        patch.object(server, "run"),
    ):
        result = runner.invoke(main, ["-s", "not-a-real-scope,transactions:read"])

    assert result.exit_code == 0
    mock_client.connect.assert_called_once_with(["not-a-real-scope", "transactions:read"])
