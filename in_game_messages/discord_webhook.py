"""Module for sending in-game messages to Discord using a webhook."""

import textwrap
import time

import discord
import requests

from .discord_messaging import DiscordMessaging
from .outbox import Outbox, UnsentMessage

TIMEOUT_SECONDS = 30


class TimeoutSession(requests.Session):
    """A session with a timeout, as Pycord doesn't set one for webhooks."""

    def request(self, *args, **kwargs) -> requests.Response:
        """Send a request."""
        kwargs.setdefault("timeout", TIMEOUT_SECONDS)
        return super().request(*args, **kwargs)


class DiscordWebhook:
    """A class to send messages to Discord without a bot.

    Webhooks can't create threads in text channels, so replies are sent to the channel.
    """

    name = "Discord webhook"

    def __init__(self, discord_webhook_url: str, show_game_name: bool = False) -> None:
        """Class constructor."""
        self.discord_webhook_url = discord_webhook_url
        self.show_game_name = show_game_name

    def send(self, outbox: Outbox) -> None:
        """Send all unsent messages to Discord and mark them as sent."""
        webhook = discord.SyncWebhook.from_url(
            self.discord_webhook_url, session=TimeoutSession()
        )
        for unsent in outbox.unsent():
            # Let's not overwhelm Discord API
            time.sleep(2)
            try:
                sent = [
                    webhook.send(embed=embed, wait=True)
                    for embed in self.construct_embeds(unsent)
                ]
            except requests.RequestException as err:
                # Don't show the original error, as it contains the secret webhook URL
                raise discord.DiscordException(
                    f"Calling Discord failed: {type(err).__name__}"
                ) from None
            outbox.mark_sent(unsent.message, str(sent[0].id))

    def construct_embeds(self, unsent: UnsentMessage) -> list[discord.Embed]:
        """Construct Discord embeds, telling which message they are a reply to."""
        embeds = DiscordMessaging.construct_discord_messages(
            unsent.message, self.show_game_name
        )
        if unsent.parent:
            text = textwrap.shorten(unsent.parent.text, 100, placeholder="...")
            embeds[0].set_footer(
                text=f"Reply to {unsent.parent.sender.name} "
                f"(turn {unsent.parent.turn}): {text}"
            )
        return embeds
