import csv
import logging
import mailbox

import pytest
from discord import DiscordException
from slack_sdk.errors import SlackApiError
from typer.testing import CliRunner

from in_game_messages.cli import app
from in_game_messages.discord_messaging import DiscordMessaging
from in_game_messages.slack_messaging import SlackMessaging

KEY = "--planets-api-key=abcd"
GAME = "--planets-game-id=374955"
RACE = "--planets-race-id=7"
SLACK = ["slack", "--slack-bot-token=token", "--slack-channel-id=channel"]
WEBHOOK = ["discord-webhook", "--discord-webhook-url=https://example.com"]
DISCORD = ["discord", "--discord-bot-token=token", "--discord-channel-id=1"]


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch, tmp_path):
    for name in ("API_KEY", "USERNAME", "PASSWORD", "GAME_ID", "RACE_ID"):
        monkeypatch.delenv(f"PLANETS_{name}", raising=False)
    monkeypatch.chdir(tmp_path)
    # The debug option changes the level of the root logger
    level = logging.getLogger().level
    yield
    logging.getLogger().setLevel(level)


@pytest.fixture
def slack_sent(monkeypatch):
    sent = []

    def send(self, outbox):
        sent.append(len(outbox.messages))

    monkeypatch.setattr(SlackMessaging, "send", send)
    return sent


@pytest.fixture
def running_games(planets_api, all_messages):
    """Two running games, of which only the latter has messages."""
    names = {1: "Empty Sector", 2: "Full/Sector"}
    planets_api.documents["account/mygames"] = {
        "games": [
            {
                "game": {"id": game_id, "name": name, "statusname": "Running"},
                "player": {"id": game_id + 10},
            }
            for game_id, name in names.items()
        ]
        + [
            {
                "game": {"id": 3, "name": "Old", "statusname": "Finished"},
                "player": {"id": 1},
            }
        ]
    }
    planets_api.documents["account/ingameactivity"] = lambda data: (
        all_messages if data["gameid"] == "2" else {"activity": []}
    )
    return planets_api


def run(*args, env=None):
    return CliRunner().invoke(app, args, env=env)


@pytest.mark.parametrize(
    "args", [[], ["send"], ["export"], ["send", "slack"], ["export", "csv"]]
)
def test_help(args):
    # Importing the app also checks that all messaging libraries can be imported
    result = run(*args, "--help")
    assert result.exit_code == 0
    assert "Usage:" in result.output


@pytest.mark.parametrize(
    "args",
    [
        [KEY, GAME, RACE, "send", *SLACK],
        ["send", KEY, GAME, RACE, *SLACK],
        [KEY, "send", GAME, RACE, *SLACK],
    ],
)
def test_options_after_command_or_group(planets_api, all_messages, slack_sent, args):
    planets_api.documents["account/ingameactivity"] = all_messages
    result = run(*args)
    assert result.exit_code == 0
    assert slack_sent == [2]
    (request,) = planets_api.called("account/ingameactivity")
    assert request == {"apikey": "abcd", "gameid": "374955", "playerid": "7"}


@pytest.mark.parametrize("args", [[GAME, "send"], ["send", GAME]])
def test_options_override_environment(planets_api, all_messages, slack_sent, args):
    planets_api.documents["account/ingameactivity"] = all_messages
    env = {
        "PLANETS_API_KEY": "abcd",
        "PLANETS_GAME_ID": "1",
        "PLANETS_RACE_ID": "7",
    }
    result = run(*args, *SLACK, env=env)
    assert result.exit_code == 0
    assert slack_sent == [2]
    (request,) = planets_api.called("account/ingameactivity")
    assert request == {"apikey": "abcd", "gameid": "374955", "playerid": "7"}


@pytest.mark.parametrize(
    ("args", "error"),
    [
        ([GAME, "export", "csv", "out.csv"], "Either API key or password"),
        ([KEY, "export", "csv", "out.csv"], "Game ID required"),
        ([KEY, "export", "mbox", "out.mbox"], "Game ID required"),
        ([KEY, GAME, "send", *SLACK], "Race ID required"),
        ([KEY, GAME, "send", *DISCORD], "Race ID required"),
    ],
)
def test_missing_options_fail(planets_api, caplog, args, error):
    result = run(*args)
    assert result.exit_code == 1
    assert error in caplog.text
    assert planets_api.calls == []


def test_login_once(planets_api, all_messages):
    planets_api.documents["login"] = {"success": True, "apikey": "key"}
    planets_api.documents["account/ingameactivity"] = all_messages
    env = {"PLANETS_USERNAME": "user", "PLANETS_PASSWORD": "pass"}
    result = run(GAME, RACE, "export", "csv", "out.csv", env=env)
    assert result.exit_code == 0
    assert planets_api.called("login") == [{"username": "user", "password": "pass"}]
    assert planets_api.called("account/ingameactivity")[0]["apikey"] == "key"


@pytest.mark.parametrize(
    "document", [{"success": False, "error": "Invalid login"}, {"success": True}]
)
def test_login_failure(planets_api, document):
    planets_api.documents["login"] = document
    env = {"PLANETS_USERNAME": "user", "PLANETS_PASSWORD": "pass"}
    assert run(GAME, "export", "csv", "out.csv", env=env).exit_code == 1


@pytest.mark.parametrize(
    "command",
    [["send", *SLACK], ["send", *DISCORD], ["export", "csv", "x"]],
)
def test_api_error_fails(planets_api, command):
    planets_api.documents["account/ingameactivity"] = {"success": False, "error": "x"}
    assert run(KEY, GAME, RACE, *command).exit_code == 1


@pytest.mark.parametrize(
    "command",
    [["send", *SLACK], ["send", *DISCORD], ["export", "csv", "x"]],
)
def test_no_messages_is_not_an_error(planets_api, command):
    planets_api.documents["account/ingameactivity"] = {"activity": []}
    assert run(KEY, GAME, RACE, *command).exit_code == 0


@pytest.mark.parametrize(
    ("command", "service", "error"),
    [
        (
            SLACK,
            SlackMessaging,
            SlackApiError("not_in_channel", {}),
        ),
        (
            DISCORD,
            DiscordMessaging,
            DiscordException("Unknown channel"),
        ),
    ],
)
def test_sending_error_fails(
    monkeypatch, planets_api, all_messages, command, service, error
):
    def fail(*args):
        raise error

    monkeypatch.setattr(service, "send", fail)
    planets_api.documents["account/ingameactivity"] = all_messages
    assert run(KEY, GAME, RACE, "send", *command).exit_code == 1


@pytest.mark.parametrize("command", [SLACK, DISCORD, WEBHOOK])
def test_dry_run(planets_api, all_messages, caplog, tmp_path, command):
    caplog.set_level(logging.INFO)
    planets_api.documents["account/ingameactivity"] = all_messages
    assert run(KEY, GAME, RACE, "send", *command, "--dry-run").exit_code == 0
    assert "Would send reply <4800693.4800541@374955.planets.nu>" in caplog.text
    assert "Would send 3 messages." in caplog.text
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("command", [SLACK, DISCORD, WEBHOOK])
def test_mark_as_sent(planets_api, all_messages, caplog, command):
    caplog.set_level(logging.INFO)
    planets_api.documents["account/ingameactivity"] = all_messages
    assert run(KEY, GAME, RACE, "send", *command, "--mark-as-sent").exit_code == 0
    assert run(KEY, GAME, RACE, "send", *command, "--dry-run").exit_code == 0
    assert "Would send 0 messages." in caplog.text


def test_send_all_running(running_games, slack_sent, tmp_path):
    # Game and race IDs are ignored
    assert run(KEY, GAME, RACE, "send", *SLACK, "--all-running").exit_code == 0
    assert slack_sent == [2]
    assert [path.name for path in tmp_path.iterdir()] == ["messages-2.mbox"]
    assert [
        (data["gameid"], data["playerid"])
        for data in running_games.called("account/ingameactivity")
    ] == [("1", "11"), ("2", "12")]


def test_send_all_running_continues_after_error(
    running_games, all_messages, slack_sent
):
    running_games.documents["account/ingameactivity"] = lambda data: (
        all_messages if data["gameid"] == "2" else {"success": False, "error": "x"}
    )
    assert run(KEY, "send", *SLACK, "--all-running").exit_code == 1
    assert slack_sent == [2]


def test_dry_run_and_mark_as_sent_fails(planets_api):
    result = run(KEY, GAME, RACE, "send", *SLACK, "--dry-run", "--mark-as-sent")
    assert result.exit_code == 1


def test_invalid_webhook_url_fails(planets_api, all_messages, caplog):
    planets_api.documents["account/ingameactivity"] = all_messages
    assert run(KEY, GAME, RACE, "send", *WEBHOOK).exit_code == 1
    assert "Invalid webhook URL" in caplog.text


def test_export_csv(planets_api, all_messages, tmp_path):
    planets_api.documents["account/ingameactivity"] = all_messages
    assert run(KEY, GAME, RACE, "export", "csv", "out.csv").exit_code == 0
    with open(tmp_path / "out.csv", newline="", encoding="utf-8") as csvfile:
        rows = list(csv.DictReader(csvfile))
    assert [(row["parent_id"], row["datetime"]) for row in rows] == [
        ("0", "2020-06-12T04:02:08"),
        ("4800541", "2020-06-12T05:46:14"),
        ("0", "2020-07-06T04:17:23"),
    ]


def test_export_mbox_for_all_players(planets_api, all_messages, tmp_path):
    planets_api.documents["game/loadinfo"] = {"players": [{"id": 1, "raceid": 2}]}
    planets_api.documents["account/ingameactivity"] = all_messages
    assert run(KEY, GAME, "export", "mbox", "out.mbox").exit_code == 0
    assert len(mailbox.mbox(tmp_path / "out.mbox")) == 3


def test_export_running_to_mbox(running_games, tmp_path):
    # Neither game nor race ID is needed, and a game without messages is skipped
    assert run(KEY, "export", "running-to-mbox", str(tmp_path)).exit_code == 0
    assert [path.name for path in tmp_path.iterdir()] == ["Full_Sector (2)"]
    assert [
        (data["gameid"], data["playerid"])
        for data in running_games.called("account/ingameactivity")
    ] == [("1", "11"), ("2", "12")]


def test_export_running_to_mbox_continues_after_error(
    running_games, all_messages, tmp_path
):
    running_games.documents["account/ingameactivity"] = lambda data: (
        all_messages if data["gameid"] == "2" else {"success": False, "error": "x"}
    )
    assert run(KEY, "export", "running-to-mbox", str(tmp_path)).exit_code == 1
    assert (tmp_path / "Full_Sector (2)").exists()


def test_export_running_to_mbox_api_error(planets_api, tmp_path):
    planets_api.documents["account/mygames"] = {"success": False, "error": "x"}
    assert run(KEY, "export", "running-to-mbox", str(tmp_path)).exit_code == 1


@pytest.mark.parametrize("args", [["--debug", "export"], ["export", "--debug"]])
def test_debug(planets_api, caplog, args):
    planets_api.documents["account/ingameactivity"] = {}
    run(KEY, GAME, RACE, *args, "csv", "out.csv")
    assert "Debug logging enabled." in caplog.text
