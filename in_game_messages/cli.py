"""Cli interface for sending in-game messages to Slack."""

import logging
import shutil
import textwrap
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Annotated, NoReturn

import typer
from discord import DiscordException
from slack_sdk.errors import SlackApiError

from in_game_messages.discord_messaging import DiscordMessaging
from in_game_messages.discord_webhook import DiscordWebhook
from in_game_messages.exporting import Exporting
from in_game_messages.messaging import Messaging
from in_game_messages.models import Message
from in_game_messages.outbox import MessagingService, Outbox
from in_game_messages.planets_api import Game, PlanetsApi, PlanetsError
from in_game_messages.slack_messaging import SlackMessaging

app = typer.Typer()
export_app = typer.Typer()
send_app = typer.Typer()
app.add_typer(export_app, name="export")
app.add_typer(send_app, name="send")

logger = logging.getLogger(__name__)


DryRun = Annotated[
    bool,
    typer.Option("--dry-run", help="Show which messages would be sent."),
]
MarkAsSent = Annotated[
    bool,
    typer.Option(
        "--mark-as-sent",
        help="Don't send the current messages now or later, only new ones after them.",
    ),
]


AllRunning = Annotated[
    bool,
    typer.Option(
        "--all-running",
        help="Send messages from all your running games, ignoring game and race IDs.",
    ),
]


@dataclass(frozen=True)
class SendOptions:
    """Options shared by all commands which send messages."""

    dry_run: bool
    mark_as_sent: bool
    all_running: bool


@dataclass
class Settings:
    """Options shared by all commands."""

    planets_api_key: str | None = None
    planets_username: str | None = None
    planets_password: str | None = None
    planets_race_id: str | None = None
    planets_game_id: str | None = None

    def api(self) -> PlanetsApi:
        """Return a planets.nu API client, logging in first if necessary."""
        if self.planets_api_key:
            return PlanetsApi(self.planets_api_key)
        if not (self.planets_username and self.planets_password):
            _fail("Either API key or password and username required!")
        try:
            return PlanetsApi.login(self.planets_username, self.planets_password)
        except PlanetsError as err:
            _fail(f"Login to planets.nu failed. {err}")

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
    dry_run: DryRun = False,
    mark_as_sent: MarkAsSent = False,
    all_running: AllRunning = False,
):
    """Send planets.nu in-game messages to Slack."""
    service = SlackMessaging(
        slack_bot_token, slack_channel_id, show_game_name=all_running
    )
    _send(ctx.obj, service, SendOptions(dry_run, mark_as_sent, all_running))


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
    dry_run: DryRun = False,
    mark_as_sent: MarkAsSent = False,
    all_running: AllRunning = False,
):
    """Send planets.nu in-game messages to Discord."""
    service = DiscordMessaging(
        discord_bot_token,
        discord_channel_id,
        discord_user_ids,
        show_game_name=all_running,
    )
    _send(ctx.obj, service, SendOptions(dry_run, mark_as_sent, all_running))


@send_app.command()
def discord_webhook(
    ctx: typer.Context,
    discord_webhook_url: str = typer.Option(..., envvar="DISCORD_WEBHOOK_URL"),
    dry_run: DryRun = False,
    mark_as_sent: MarkAsSent = False,
    all_running: AllRunning = False,
):
    """Send planets.nu in-game messages to Discord using a webhook."""
    service = DiscordWebhook(discord_webhook_url, show_game_name=all_running)
    _send(ctx.obj, service, SendOptions(dry_run, mark_as_sent, all_running))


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
    api = settings.api()
    failed = []
    for game in _get_running_games(api):
        # Game names are free text, so they might contain directory separators
        name = game.name.replace("/", "_").replace("\\", "_")
        try:
            messages = _fetch(api, game.id, game.player_id)
        except PlanetsError as err:
            logger.error("Could not get messages from game %s: %s", game.id, err)
            failed.append(game.id)
            continue
        _save_mbox(messages, game.id, outdir / f"{name} ({game.id})")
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
    messages = _get_messages(settings.api(), game_id, settings.planets_race_id)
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
    messages = _get_messages(settings.api(), game_id, settings.planets_race_id)
    _save_mbox(messages, game_id, outfile)


@app.callback()
@export_app.callback(help="Export in-game messages to various formats.")
@send_app.callback(help="Send in-game messages to instant messaging systems.")
def main(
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


def _fetch(api: PlanetsApi, game_id: str, race_id: str | None) -> list[Message]:
    """Return messages of a single race, or of all races if it isn't given."""
    logger.info("Fetching messages for game %s.", game_id)
    messaging = Messaging(api)
    if race_id:
        messages = messaging.get_messages_from_game(game_id, race_id)
    else:
        messages = messaging.get_all_messages_from_game(game_id)
    if not messages:
        # Not an error, as new games don't have any messages
        logger.info("No messages in game %s.", game_id)
    return messages


def _get_messages(api: PlanetsApi, game_id: str, race_id: str | None) -> list[Message]:
    """Return messages from a game, or exit if they can't be fetched."""
    try:
        return _fetch(api, game_id, race_id)
    except PlanetsError as err:
        _fail(f"Could not get messages from game {game_id}: {err}")


def _get_running_games(api: PlanetsApi) -> list[Game]:
    """Return running games, or exit if they can't be fetched."""
    logger.info("Getting list of active games.")
    try:
        games = api.get_running_games()
    except PlanetsError as err:
        _fail(f"Failed to get running games from planets.nu. {err}")
    logger.info("Found games: %s", ", ".join(game.id for game in games))
    return games


def _send(settings: Settings, service: MessagingService, options: SendOptions) -> None:
    """Send new messages from one or all running games to a messaging service."""
    if options.dry_run and options.mark_as_sent:
        _fail("Use only one of --dry-run and --mark-as-sent.")
    if options.all_running:
        api = settings.api()
        games = {game.id: game.player_id for game in _get_running_games(api)}
    else:
        games = {settings.game_id(): settings.race_id()}
        api = settings.api()

    failed = []
    for game_id, player_id in games.items():
        try:
            _send_game(api, game_id, player_id, service, options)
        except PlanetsError as err:
            logger.error("Could not get messages from game %s: %s", game_id, err)
            failed.append(game_id)
        except (DiscordException, SlackApiError) as err:
            logger.error(
                "Sending messages from game %s to %s failed: %s",
                game_id,
                service.name,
                err,
            )
            failed.append(game_id)
    if failed:
        _fail(f"Failed games: {', '.join(failed)}")


def _send_game(
    api: PlanetsApi,
    game_id: str,
    player_id: str,
    service: MessagingService,
    options: SendOptions,
) -> None:
    """Send new messages from a game to a messaging service."""
    messages = _fetch(api, game_id, player_id)
    if not messages:
        return
    mbox_path = Path(f"messages-{game_id}.mbox")
    if options.dry_run:
        _show_unsent(messages, mbox_path)
        return
    outbox = Outbox(messages, mbox_path)
    if options.mark_as_sent:
        for unsent in outbox.unsent():
            outbox.mark_sent(unsent.message)
        return
    logger.info("Sending messages from game %s to %s.", game_id, service.name)
    service.send(outbox)
    logger.info("Messages sent.")


def _show_unsent(messages: list[Message], mbox_path: Path) -> None:
    """Log messages which would be sent."""
    count = 0
    with TemporaryDirectory() as directory:
        # Use a copy, as opening a mailbox creates it if it doesn't exist
        mbox_copy = Path(directory) / "mbox"
        if mbox_path.exists():
            shutil.copyfile(mbox_path, mbox_copy)
        for unsent in Outbox(messages, mbox_copy).unsent():
            count += 1
            logger.info(
                "Would send %s %s from %s: %s",
                "reply" if unsent.parent else "message",
                unsent.message.msgid,
                unsent.message.sender.name,
                textwrap.shorten(unsent.message.text, 60, placeholder="..."),
            )
    logger.info("Would send %d messages.", count)


def _save_mbox(messages: list[Message], game_id: str, outfile: Path) -> None:
    """Save messages to a mailbox file."""
    if messages:
        logger.info("Saving messages from game %s to %s.", game_id, outfile)
        exporting = Exporting()
        exporting.to_mbox(messages, outfile)
        logger.info("Messages saved.")
