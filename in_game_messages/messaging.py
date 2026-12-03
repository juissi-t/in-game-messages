"""Messaging module and helper utilities for fetching in-game messages."""

import base64
import hashlib
import re
import struct
from datetime import UTC, datetime, timedelta

from .models import Message, Sender
from .planets_api import PlanetsApi

FILETIME_EPOCH = datetime(1601, 1, 1, tzinfo=UTC)
IMAGE_URL = "https://mobile.planets.nu/img"
PROFILE_URL = "https://profiles2.planets.nu"
RACE_IMAGE_IDS = {
    "The Feds": "1",
    "The Lizards": "2",
    "The Bird Men": "3",
    "The Fascists": "4",
    "The Fury": "4",
    "The Privateers": "5",
    "The Cyborg": "6",
    "The Crystals": "7",
    "The Evil Empire": "8",
    "The Robots": "9",
    "The Rebels": "10",
    "The Colonies": "11",
    "The Horwasp": "12",
}


class Messaging:
    """A class to fetch messages for a game from planets.nu."""

    def __init__(self, api: PlanetsApi) -> None:
        """Class constructor."""
        self.api = api

    def get_messages_from_game(
        self, planets_game_id: str, planets_player_id: str
    ) -> list[Message]:
        """Get messages for a single player from a game."""
        activity = self.api.get_activity(planets_game_id, planets_player_id)
        messages = [parse_message(document) for document in activity]
        return sorted(messages, key=lambda message: message.date)

    def get_all_messages_from_game(self, planets_game_id: str) -> list[Message]:
        """Get messages for all players from a game."""
        messages = []
        for player_id in self.api.get_player_ids(planets_game_id):
            for message in self.get_messages_from_game(planets_game_id, player_id):
                # The same message is visible to its sender and all recipients
                if message not in messages:
                    messages.append(message)
        return sorted(messages, key=lambda message: message.date)


def parse_message(document: dict) -> Message:
    """Parse a message and its replies from a planets.nu API document."""
    # If there are no recipients, the sender is the only participant
    target_names = document["targetname"] or document["sourcename"]
    participants = [name.strip() for name in target_names.split(",")]
    participants.append(document["sourcename"])

    message = _parse(document, participants)
    replies = [
        _parse(reply, participants, message) for reply in document["_replies"] or []
    ]
    message.replies = sorted(replies, key=lambda reply: reply.date)
    return message


def _parse(
    document: dict, participants: list[str], parent: Message | None = None
) -> Message:
    """Parse a single message or reply, sent to all other participants."""
    game_id = document["gameid"]
    sender_name = document["sourcename"]
    date = datetime.strptime(document["dateadded"], "%Y-%m-%dT%H:%M:%S").replace(
        tzinfo=UTC
    )
    recipients = {name: email_from_name(name, game_id) for name in participants}
    if len(recipients) > 1:
        recipients.pop(sender_name, None)
    return Message(
        id=document["id"],
        game_id=game_id,
        game_name=document["gamename"],
        turn=document["turn"],
        date=date,
        text=document["message"].replace("<br/>", "\n"),
        sender=Sender(
            name=sender_name,
            email=email_from_name(sender_name, game_id),
            icon_url=icon_url(document),
        ),
        recipients=recipients,
        msgid=f"<{document['id']}.{document['parentid']}@{game_id}.planets.nu>",
        thread_index=(
            reply_thread_index(date, parent.thread_index)
            if parent
            else new_thread_index(document["id"], date)
        ),
        thread_topic=parent.thread_topic if parent else f"Turn {document['turn']}",
        parent_msgid=parent.msgid if parent else None,
    )


def new_thread_index(message_id: int, date: datetime) -> str:
    """Construct a thread index to allow threading in Outlook."""
    # Convert to FILETIME (100 nanoseconds since 1601) and get first 6 bytes
    filetime = int((date - FILETIME_EPOCH).total_seconds()) * 10000000
    filetime_bytes = struct.pack(">Q", filetime)[:6]

    # Generate a md5 hash of the message ID and append to the thread index
    guid = hashlib.md5(str(message_id).encode("utf-8")).digest()
    return base64.b64encode(filetime_bytes + guid).decode()


def reply_thread_index(date: datetime, parent_thread_index: str) -> str:
    """Construct a thread index for a reply using the parent index as a base."""
    parent_bytes = base64.b64decode(parent_thread_index)

    # Calculate the first 6 bytes to get parent thread filetime
    filetime = struct.unpack(">Q", parent_bytes[0:6] + b"\0\0")[0]
    parent_date = FILETIME_EPOCH + timedelta(microseconds=filetime // 10)

    # Find out time difference between parent message and reply
    difference = int((date - parent_date).total_seconds() * 10000000)
    difference_bits = f"{difference:064b}"

    # Convert to binary string, then bytes, and finally pack all together
    reply_bytes = int("0" + difference_bits[15:46] + "00110001", 2).to_bytes(
        5, byteorder="big"
    )
    return base64.b64encode(struct.pack(">22s5s", parent_bytes, reply_bytes)).decode()


def email_from_name(name: str, game_id: int) -> str:
    """Create a faux e-mail address from an in-game name."""
    # Remove the race, and characters which have a special meaning in addresses
    address = re.sub(r"\([^()]*\)", "", name)
    address = re.sub(r'[\s"(),:;<>@\[\\\]]', "", address)
    display_name = name.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{display_name}" <{address}@{game_id}.planets.nu>'


def icon_url(document: dict) -> str:
    """Return an icon URL for the sender of a message."""
    for race_name, image_id in RACE_IMAGE_IDS.items():
        if document["sourcename"].endswith(f"({race_name})"):
            return f"{IMAGE_URL}/races/race-{image_id}.jpg"
    if document["sourcename"] == document["gamename"]:
        return f"{IMAGE_URL}/ui/league-logo-400-drop.png"
    return f"{PROFILE_URL}/{document['sourceid']}"
