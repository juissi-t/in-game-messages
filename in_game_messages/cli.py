"""Cli interface for sending in-game messages to Slack."""

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import NoReturn

import typer
from discord import DiscordException
from slack_sdk.errors import SlackApiError

from in_game_messages.discord_messaging import DiscordMessaging
from in_game_messages.exporting import Exporting
from in_game_messages.messaging import Messaging, PlanetsError, planets_post
from in_game_messages.slack_messaging import SlackMessaging

app = typer.Typer()
export_app = typer.Typer()
send_app = typer.Typer()
app.add_typer(export_app, name="export")
app.add_typer(send_app, name="send")

logger = logging.getLogger(__name__)


@dataclass
class Settings:
    """Options shared by all commands."""

    planets_api_key: str | None = None
    planets_username: str | None = None
    planets_password: str | None = None
    planets_race_id: str | None = None
    planets_game_id: str | None = None

    def api_key(self) -> str:
        """Return the planets.nu API key, logging in first if necessary."""
        if not self.planets_api_key:
            if not (self.planets_username and self.planets_password):
                _fail("Either API key or password and username required!")
            self.planets_api_key = _login(self.planets_username, self.planets_password)
        return self.planets_api_key

    def game_id(self) -> str:
        """Return the game ID, which is required."""
        if not self.planets_game_id:
            _fail("Game ID required! Use --planets-game-id or PLANETS_GAME_ID.")
        return self.planets_game_id

    def race_id(self) -> str:
        """Return the race ID, which is required when sending messages."""
        if not self.planets_race_id:
            _fail("Race ID required! Use --planets-race-id or PLANETS_RACE_ID.")
        return self.planets_race_id


@send_app.command()
def slack(
    ctx: typer.Context,
    slack_bot_token: str = typer.Option(..., envvar="SLACK_BOT_TOKEN"),
    slack_channel_id: str = typer.Option(..., envvar="SLACK_CHANNEL_ID"),
):
    """Send planets.nu in-game messages to Slack."""
    settings: Settings = ctx.obj
    game_id = settings.game_id()
    messages = _get_messages(settings.api_key(), game_id, settings.race_id())
    if messages:
        logger.info("Sending messages from game %s to Slack.", game_id)
        slack_messaging = SlackMessaging(
            slack_bot_token,
            slack_channel_id,
        )
        try:
            slack_messaging.send_new_messages_to_slack(messages, game_id)
        except SlackApiError as err:
            _fail(f"Sending messages to Slack failed: {err}")
        logger.info("Messages sent.")


@send_app.command()
def discord(
    ctx: typer.Context,
    discord_bot_token: str = typer.Option(..., envvar="DISCORD_BOT_TOKEN"),
    discord_channel_id: int = typer.Option(..., envvar="DISCORD_CHANNEL_ID"),
    discord_user_ids: list[int] | None = typer.Option(
        None,
        envvar="DISCORD_USER_IDS",
        help="List of Discord user IDs which will be added to threads",
    ),
):
    """Send planets.nu in-game messages to Discord."""
    settings: Settings = ctx.obj
    game_id = settings.game_id()
    messages = _get_messages(settings.api_key(), game_id, settings.race_id())
    if messages:
        logger.info("Sending messages from game %s to Discord.", game_id)
        discord_messaging = DiscordMessaging(
            discord_bot_token, discord_channel_id, discord_user_ids
        )
        try:
            discord_messaging.send_new_messages_to_discord(messages, game_id)
        except DiscordException as err:
            _fail(f"Sending messages to Discord failed: {err}")
        logger.info("Messages sent.")


@export_app.command()
def running_to_mbox(
    ctx: typer.Context,
    outdir: Path = typer.Argument(
        ...,
        help="Directory to store mailbox files in",
        exists=True,
        file_okay=False,
        writable=True,
    ),
):
    """Export planets.nu in-game messages for all your running games to a mailbox."""
    settings: Settings = ctx.obj
    api_key = settings.api_key()
    logger.info("Getting list of active games.")
    games = _get_running_games(api_key)
    logger.info("Found games: %s", ", ".join(games.keys()))
    failed = []
    for game_id, game in games.items():
        # Game names are free text, so they might contain directory separators
        name = game["name"].replace("/", "_").replace("\\", "_")
        try:
            messages = _fetch(api_key, game_id, str(game["race"]))
        except PlanetsError as err:
            logger.error("Could not get messages from game %s: %s", game_id, err)
            failed.append(game_id)
            continue
        _save_mbox(messages, game_id, outdir / f"{name} ({game_id})")
    if failed:
        _fail(f"Exporting failed for games: {', '.join(failed)}")


@export_app.command()
def csv(
    ctx: typer.Context,
    outfile: Path = typer.Argument(
        ..., help="Path of the CSV file to use (will be overwritten!)"
    ),
):
    """Export planets.nu in-game messages to a CSV (comma-separated values) file."""
    settings: Settings = ctx.obj
    game_id = settings.game_id()
    messages = _get_messages(settings.api_key(), game_id, settings.planets_race_id)
    if messages:
        logger.info("Saving messages from game %s to %s.", game_id, outfile)
        exporting = Exporting()
        exporting.to_csv(messages, outfile)
        logger.info("Messages saved.")


@export_app.command()
def mbox(
    ctx: typer.Context,
    outfile: Path = typer.Argument(..., help="Path of the mailbox to use"),
):
    """Export planets.nu in-game messages to a mailbox file."""
    settings: Settings = ctx.obj
    game_id = settings.game_id()
    messages = _get_messages(settings.api_key(), game_id, settings.planets_race_id)
    _save_mbox(messages, game_id, outfile)


@app.callback()
@export_app.callback(help="Export in-game messages to various formats.")
@send_app.callback(help="Send in-game messages to instant messaging systems.")
def main(  # noqa: PLR0913, PLR0917 - CLI options
    ctx: typer.Context,
    planets_api_key: str | None = typer.Option(
        default=None,
        envvar="PLANETS_API_KEY",
        help="planets.nu API key (required when not using username and password).",
    ),
    planets_username: str | None = typer.Option(
        default=None,
        envvar="PLANETS_USERNAME",
        help="planets.nu username (required when not using API key).",
    ),
    planets_password: str | None = typer.Option(
        default=None,
        envvar="PLANETS_PASSWORD",
        help="planets.nu password (required when not using API key).",
    ),
    planets_race_id: str | None = typer.Option(
        default=None,
        envvar="PLANETS_RACE_ID",
        help="Race ID to fetch messages for, or your player number if the game has "
        "several players with the same race. Fetch for all players if empty "
        "(fetching messages for all players works only for finished games).",
    ),
    planets_game_id: str | None = typer.Option(
        default=None,
        envvar="PLANETS_GAME_ID",
        help="Game ID, found in the game settings or in the game page URL "
        "(not used when exporting all running games).",
    ),
    debug: bool = typer.Option(False, "--debug"),
):
    """In-game messaging helpers for planets.nu."""
    # This is called for both the main command and the command group, so that the
    # options can be given after either of them.
    logging.basicConfig(level=logging.INFO)
    if debug:
        logging.getLogger().setLevel(logging.DEBUG)
        logger.debug("Debug logging enabled.")

    settings = ctx.ensure_object(Settings)
    options = {
        "planets_api_key": planets_api_key,
        "planets_username": planets_username,
        "planets_password": planets_password,
        "planets_race_id": planets_race_id,
        "planets_game_id": planets_game_id,
    }
    for name, value in options.items():
        source = ctx.get_parameter_source(name)
        # An environment variable must not override an option of the main command
        given = source is not None and source.name == "COMMANDLINE"
        if given or getattr(settings, name) is None:
            setattr(settings, name, value)


def _fail(message: str) -> NoReturn:
    """Log an error and exit with a status telling that the command failed."""
    logger.error(message)
    raise typer.Exit(code=1)


def _login(username: str, password: str) -> str:
    """Return planets.nu API key after logging in using username and password."""
    try:
        document = planets_post("login", {"username": username, "password": password})
    except PlanetsError as err:
        _fail(f"Login to planets.nu failed. {err}")
    if "apikey" not in document:
        _fail("Login to planets.nu failed.")
    logger.info("Login to planets.nu successful.")
    return document["apikey"]


def _get_running_games(api_key: str) -> dict:
    """Return a list of running games for a user."""
    try:
        document = planets_post("account/mygames", {"apikey": api_key})
    except PlanetsError as err:
        _fail(f"Failed to get running games from planets.nu. {err}")
    return {
        str(game["game"]["id"]): {
            "name": game["game"]["name"],
            "race": game["player"]["id"],
        }
        for game in document.get("games", [])
        if game["game"]["statusname"] == "Running"
    }


def _fetch(api_key: str, game_id: str, race_id: str | None) -> list:
    """Return messages of a single race, or of all races if it isn't given."""
    logger.info("Fetching messages for game %s.", game_id)
    messaging = Messaging(api_key)
    if race_id:
        messages = messaging.get_messages_from_game(game_id, race_id)
    else:
        messages = messaging.get_all_messages_from_game(game_id)
    if not messages:
        # Not an error, as new games don't have any messages
        logger.info("No messages in game %s.", game_id)
    return messages


def _get_messages(api_key: str, game_id: str, race_id: str | None) -> list:
    """Return messages from a game, or exit if they can't be fetched."""
    try:
        return _fetch(api_key, game_id, race_id)
    except PlanetsError as err:
        _fail(f"Could not get messages from game {game_id}: {err}")


def _save_mbox(messages: list, game_id: str, outfile: Path) -> None:
    """Save messages to a mailbox file."""
    if messages:
        logger.info("Saving messages from game %s to %s.", game_id, outfile)
        exporting = Exporting()
        exporting.to_mbox(messages, outfile)
        logger.info("Messages saved.")
