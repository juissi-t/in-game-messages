"""Slack Messaging module and for sending in-game messages to Slack."""

import html
import logging
import time

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from slack_sdk.http_retry import all_builtin_retry_handlers
from slack_sdk.web.slack_response import SlackResponse

from .models import Message, Sender
from .outbox import Outbox


class SlackMessaging:
    """A class used to parse in-game messages and send them to Slack."""

    name = "Slack"

    def __init__(
        self,
        slack_bot_token: str,
        slack_channel_id: str,
        show_game_name: bool = False,
    ) -> None:
        """Class constructor."""
        super().__init__()
        self.slack_channel_id = slack_channel_id
        self.show_game_name = show_game_name
        # The default handlers don't retry when hitting a rate limit
        self.slack_client = WebClient(
            token=slack_bot_token, retry_handlers=all_builtin_retry_handlers()
        )
        self.logger = logging.getLogger(__name__)

    def send_slack_message(
        self, text: str, sender: Sender, parent: str | None = None
    ) -> SlackResponse:
        """Send Slack message to the configured channel."""
        try:
            # Call the chat.postMessage method using the WebClient
            result = self.slack_client.chat_postMessage(
                channel=self.slack_channel_id,
                text=text,
                username=sender.name,
                icon_url=sender.icon_url,
                thread_ts=parent,
            )
            self.logger.debug(result)

            if parent:
                time.sleep(1)
                child_pl = self.slack_client.chat_getPermalink(
                    channel=self.slack_channel_id, message_ts=result["ts"]
                )
                text = f"<{child_pl['permalink']}|New message in thread>"
                channel_result = self.slack_client.chat_postMessage(
                    channel=self.slack_channel_id,
                    text=text,
                    username=sender.name,
                    icon_url=sender.icon_url,
                )
                self.logger.debug(channel_result)

            return result

        except SlackApiError as err:
            self.logger.error("Error posting message: %s", err)
            raise

    def send(self, outbox: Outbox) -> None:
        """Send all unsent messages to Slack and mark them as sent."""
        for unsent in outbox.unsent():
            # Let's not overwhelm Slack API
            time.sleep(2)
            response = self.send_slack_message(
                self.construct_slack_message(unsent.message, self.show_game_name),
                unsent.message.sender,
                unsent.parent_id,
            )
            outbox.mark_sent(unsent.message, response["ts"])

    @staticmethod
    def construct_slack_message(message: Message, show_game_name: bool = False) -> str:
        """Construct a Slack message from an in-game message."""

        def escape(text: str) -> str:
            # Slack uses these characters for links and mentions
            return html.escape(html.unescape(text), quote=False)

        turn_str = f"*{escape(message.heading(show_game_name))}*"
        to_str = f"*To:* {escape(', '.join(message.recipients))}"
        date_str = f"*Date*: {message.iso_date}"
        body_str = escape(message.text)
        return f"{turn_str}\n{to_str}\n{date_str}\n\n{body_str}"
