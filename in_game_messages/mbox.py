"""Mailbox module for storing in-game messages."""

import email
import logging
import mailbox
from pathlib import Path

from .models import Message


class Mbox:
    """A utility class used to handle faux e-mail messages."""

    def __init__(
        self,
        mbox_path: Path,
    ) -> None:
        """Class constructor."""
        super().__init__()
        self.mailbox = mailbox.mbox(mbox_path, create=True)
        self.logger = logging.getLogger(__name__)

    def get_message_ids(self) -> dict:
        """Return message IDs from a mailbox."""
        message_ids = {}
        for message in self.mailbox.itervalues():
            message_ids[message["Message-ID"]] = message["X-Slack-ID"]
        return message_ids

    def save_email_message(
        self,
        message: Message,
        thread_id: str | None = None,
    ) -> bool:
        """Construct an e-mail from an in-game message and save it to a mailbox."""
        try:
            # Construct the message and save to mailbox
            msg = email.message.EmailMessage()
            msg["From"] = message.sender.email
            msg["To"] = ", ".join(message.recipients.values())
            msg["Subject"] = f"Turn {message.turn}"
            msg["Message-ID"] = message.msgid
            msg["X-Slack-ID"] = thread_id
            msg["Thread-Index"] = message.thread_index
            msg["Thread-Topic"] = message.thread_topic
            msg["Date"] = message.date.replace(tzinfo=None)
            msg.set_content(message.text)
            if message.parent_msgid:
                msg["References"] = message.parent_msgid
                msg["In-Reply-To"] = message.parent_msgid
            self.mailbox.add(msg)
            return True
        except mailbox.Error as err:
            self.logger.error("Saving message to mailbox failed: %s", err)
            return False
