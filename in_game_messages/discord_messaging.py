"""Discord Messaging module and for sending in-game messages to Discord."""

import asyncio
import logging

import discord

from .models import Message
from .outbox import Outbox

# Maximum length of an embed description
MAX_DESCRIPTION_LENGTH = 4096
# Maximum length of a thread name
MAX_THREAD_NAME_LENGTH = 100


class DiscordMessaging:
    """A class used to parse in-game messages and send them to Discord.

    Only the Discord REST API is used. There's no need for a gateway connection, as
    we don't react to any events.
    """

    name = "Discord"

    def __init__(
        self,
        discord_bot_token: str,
        discord_channel_id: int,
        discord_user_ids: list[int] | None = None,
        show_game_name: bool = False,
    ) -> None:
        """Class constructor."""
        self.discord_bot_token = discord_bot_token
        self.discord_channel_id = discord_channel_id
        self.discord_user_ids = discord_user_ids or []
        self.show_game_name = show_game_name
        self.logger = logging.getLogger(__name__)

    def send(self, outbox: Outbox) -> None:
        """Send all unsent messages to Discord and mark them as sent."""
        asyncio.run(self._send_unsent(outbox))

    async def _send_unsent(self, outbox: Outbox) -> None:
        """Log in to Discord and send messages."""
        async with discord.Client(intents=discord.Intents.default()) as client:
            await client.login(self.discord_bot_token)
            channel = await client.fetch_channel(self.discord_channel_id)
            if not isinstance(channel, discord.TextChannel):
                raise discord.InvalidArgument(
                    f"Channel {self.discord_channel_id} is not a text channel"
                )

            for unsent in outbox.unsent():
                if not unsent.parent or not unsent.parent_id:
                    # Also replies whose parent was marked as sent without sending it
                    discord_id = await self._send(channel, unsent.message)
                    outbox.mark_sent(unsent.message, str(discord_id))
                elif await self._send_reply(
                    client, channel, unsent.message, unsent.parent, unsent.parent_id
                ):
                    outbox.mark_sent(unsent.message, unsent.parent_id)

    async def _send_reply(
        self,
        client: discord.Client,
        channel: discord.TextChannel,
        reply: Message,
        parent: Message,
        parent_id: str,
    ) -> bool:
        """Send a reply to the thread of its parent, and tell if it was possible."""
        # A thread has the same ID as the message it was created from. Sending to an
        # archived thread unarchives it.
        thread = client.get_partial_messageable(int(parent_id))
        try:
            await self._send(thread, reply)
        except discord.NotFound:
            try:
                await self._create_thread(client, channel, parent, int(parent_id))
            except discord.NotFound:
                self.logger.error(
                    "Message %s not found from Discord, not sending reply %s",
                    parent.msgid,
                    reply.msgid,
                )
                return False
            await self._send(thread, reply)
        return True

    async def _create_thread(
        self,
        client: discord.Client,
        channel: discord.TextChannel,
        msg: Message,
        discord_id: int,
    ) -> None:
        """Create a thread from a message, and add the configured users to it."""
        self.logger.debug("Creating a new thread for Discord msg ID %s", discord_id)
        if not isinstance(channel.guild, discord.Guild):
            # Fetched channels have only the guild ID, which isn't enough for threads
            channel.guild = await client.fetch_guild(channel.guild.id)
        message = await channel.fetch_message(discord_id)
        name = f"{msg.heading(self.show_game_name)} - {msg.sender.name}"
        thread = await message.create_thread(name=name[:MAX_THREAD_NAME_LENGTH])
        for user_id in self.discord_user_ids:
            await thread.add_user(discord.Object(user_id))

    async def _send(self, channel: discord.abc.Messageable, message: Message) -> int:
        """Send a message to a channel or a thread, and return its Discord ID."""
        embeds = self.construct_discord_messages(message, self.show_game_name)
        # Let's not overwhelm Discord API
        await asyncio.sleep(2)
        sent = await channel.send(embed=embeds[0])
        for embed in embeds[1:]:
            await channel.send(embed=embed)
        return sent.id

    @staticmethod
    def construct_discord_messages(
        message: Message, show_game_name: bool = False
    ) -> list[discord.Embed]:
        """Construct Discord embeds from an in-game message.

        Long messages are split to multiple embeds, which need to be sent separately
        because of the maximum total length of embeds in a Discord message.
        """
        text = message.text
        parts = [
            text[i : i + MAX_DESCRIPTION_LENGTH]
            for i in range(0, len(text), MAX_DESCRIPTION_LENGTH)
        ] or [""]

        first = discord.Embed(
            timestamp=message.date,
            title=f"***{message.heading(show_game_name)}***",
            description=parts[0],
        )
        first.set_author(
            name=message.sender.name,
            icon_url=message.sender.icon_url,
        )
        first.add_field(name="To", value=", ".join(message.recipients))

        return [first, *(discord.Embed(description=part) for part in parts[1:])]
