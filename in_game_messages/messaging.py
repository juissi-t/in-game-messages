"""Messaging module and helper utilities for fetching in-game messages."""

import base64
import hashlib
import logging
import re
import struct
from datetime import UTC, datetime, timedelta

import requests


class PlanetsError(Exception):
    """Raised when a planets.nu API call fails."""


def planets_post(path: str, payload: dict) -> dict:
    """Call the planets.nu API and return the response document."""
    try:
        resp = requests.post(f"https://api.planets.nu/{path}", data=payload, timeout=30)
        resp.raise_for_status()
        document = resp.json()
    except requests.RequestException as err:
        raise PlanetsError(f"Calling planets.nu failed: {err}") from err
    # Errors are returned with the HTTP status 200
    if document.get("success") is False:
        # Server errors contain a stack trace after the first line
        error = str(document.get("error", "unknown error")).split("\n")[0].strip()
        raise PlanetsError(f"planets.nu returned an error: {error}")
    return document


class Messaging:
    """A class to fetch messages for a game from planets.nu."""

    def __init__(self, planets_api_key: str) -> None:
        """Class constructor."""
        super().__init__()
        self.planets_api_key = planets_api_key
        self.logger = logging.getLogger(__name__)

    def get_messages_from_game(
        self, planets_game_id: str, planets_race_id: str
    ) -> list:
        """Get messages for a single race from a game."""
        payload = {
            "apikey": self.planets_api_key,
            "gameid": planets_game_id,
            "playerid": planets_race_id,
        }

        document = planets_post("account/ingameactivity", payload)

        if "activity" in document:
            messages = []
            activity = document["activity"]
            for message in sorted(activity, key=lambda x: x["dateadded"]):
                message["msgid"] = self.construct_msg_id(message)
                message["threadindex"] = self.construct_outlook_thread_index(message)
                message["threadtopic"] = f"Turn {message['turn']}"
                participants = self.get_message_participants(message)
                # Remove sender from the recipients list. Don't care if something fails.
                recipients = participants.copy()
                if len(recipients) > 1:
                    recipients.pop(message["sourcename"], None)
                message["recipients"] = recipients
                message["sender"] = {
                    "name": message["sourcename"],
                    "email": self.email_from_name(
                        message["sourcename"], message["gameid"]
                    ),
                    "icons": self.icon_from_message(message),
                }
                message["replies"] = []
                for reply in message["_replies"] or []:
                    reply["parentmsgid"] = message["msgid"]
                    reply["threadindex"] = self.construct_outlook_thread_index(
                        reply, message["threadindex"]
                    )
                    reply["threadtopic"] = message["threadtopic"]
                    reply["msgid"] = self.construct_msg_id(reply)
                    reply_recipients = participants.copy()
                    if len(reply_recipients) > 1:
                        reply_recipients.pop(reply["sourcename"], None)
                    reply["recipients"] = reply_recipients
                    reply["sender"] = {
                        "name": reply["sourcename"],
                        "email": self.email_from_name(
                            reply["sourcename"], reply["gameid"]
                        ),
                        "icons": self.icon_from_message(reply),
                    }
                    message["replies"].append(reply)
                messages.append(message)
            return messages

        self.logger.info("No messages found. Response: %s", document)
        return []

    def get_all_messages_from_game(self, planets_game_id: str) -> list:
        """Get messages for all players from a game."""
        messages = []
        for player_id in self.get_player_ids_for_game(planets_game_id):
            messages.extend(self.get_messages_from_game(planets_game_id, player_id))
        # Deduplicate the list
        dedup_messages = []
        for message in messages:
            if message not in dedup_messages:
                dedup_messages.append(message)
        return sorted(dedup_messages, key=lambda x: x["dateadded"])

    def get_player_ids_for_game(self, planets_game_id: str) -> list[str]:
        """Get player IDs from a game.

        These are the same as race IDs only in games with one player for each race.
        """
        player_ids = []
        payload = {"apikey": self.planets_api_key, "gameid": planets_game_id}
        document = planets_post("game/loadinfo?version=1", payload)
        if "players" in document:
            for player in document["players"]:
                player_ids.append(str(player["id"]))
        else:
            self.logger.info("No players found for game %s.", planets_game_id)
        return player_ids

    def get_message_participants(self, message: dict) -> dict:
        """Get a dict of message participants and their faux emails."""
        # Create a participants list with both sender and recipients
        participants = {}
        for name in (message["targetname"] or message["sourcename"]).split(","):
            participants[name.strip()] = self.email_from_name(
                name.strip(), message["gameid"]
            )
        participants[message["sourcename"]] = self.email_from_name(
            message["sourcename"], message["gameid"]
        )
        return participants

    @staticmethod
    def construct_outlook_thread_index(
        message: dict, parent_thread_index: str | None = None
    ) -> str:
        """Construct a thread index to allow threading in Outlook."""
        thread_index = ""
        if "thread-index" in message:
            thread_index = message["thread-index"]

        if parent_thread_index and not thread_index:
            # Construct a thread index using parent index as base
            parent_bytes = base64.b64decode(parent_thread_index)

            # Calculate the first 6 bytes to get parent thread filetime
            filetime = struct.unpack(">Q", parent_bytes[0:6] + b"\0\0")[0]
            parent_ts = datetime(1601, 1, 1, tzinfo=UTC) + timedelta(
                microseconds=filetime // 10
            )

            # Find out time difference in microseconds between parent message and reply
            message_td = (
                datetime.strptime(
                    f"{message['dateadded']}UTC", "%Y-%m-%dT%H:%M:%S%Z"
                ).replace(tzinfo=UTC)
                - parent_ts
            )
            message_td_bin = f"{int(message_td.total_seconds() * 10000000):064b}"

            # Convert to binary string, then bytes, and finally pack all together
            message_ft_bytes = int(
                "0" + message_td_bin[15:46] + "00110001", 2
            ).to_bytes(5, byteorder="big")
            thread_index_bytes = struct.pack(">22s5s", parent_bytes, message_ft_bytes)

            # Base64 encode and return as a string
            thread_index = str(base64.b64encode(thread_index_bytes), "utf-8")

        elif not thread_index:
            # Construct a new thread index based on the message timestamp
            dateadded = datetime.strptime(
                f"{message['dateadded']}UTC", "%Y-%m-%dT%H:%M:%S%Z"
            ).replace(tzinfo=UTC)
            # Convert to FILETIME epoch (microseconds since 1601) and get first 6 bytes
            delta = datetime(1970, 1, 1, tzinfo=UTC) - datetime(1601, 1, 1, tzinfo=UTC)
            filetime = int(dateadded.timestamp() + delta.total_seconds()) * 10000000
            filetime_bytes = struct.pack(">Q", filetime)[:6]

            # Generate a md5 hash of the message ID and append to the thread index
            guid = hashlib.md5(str(message["id"]).encode("utf-8")).digest()
            thread_index_bytes = filetime_bytes + guid

            # Base64 encode and return as a string
            thread_index = str(base64.b64encode(thread_index_bytes), "utf-8")

        return thread_index

    @staticmethod
    def construct_msg_id(message: dict) -> str:
        """Construct a unique message ID for an in-game message."""
        msg_id = str(message["id"])
        parent_id = str(message["parentid"])
        return f"<{msg_id}.{parent_id}@{message['gameid']}.planets.nu>"

    @staticmethod
    def email_from_name(name: str, game_id: str) -> str:
        """Create a faux e-mail address from an in-game name."""
        # Remove the race, and characters which have a special meaning in addresses
        address = re.sub(r"\([^()]*\)", "", name)
        address = re.sub(r'[\s"(),:;<>@\[\\\]]', "", address)
        display_name = name.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{display_name}" <{address}@{game_id}.planets.nu>'

    @staticmethod
    def icon_from_message(message: dict) -> dict:
        """Return an icon URL from in-game name."""
        base_url = "https://mobile.planets.nu/img/"
        races = {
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

        sender_id = (
            None
            if message["sourcename"] == message["gamename"]
            else f"https://profiles2.planets.nu/{message['sourceid']}"
        )

        icons = {
            "league": f"{base_url}ui/league-logo-400-drop.png",
            "player": sender_id,
            "race": None,
        }

        for race_name, race_id in races.items():
            if message["sourcename"].endswith(f"({race_name})"):
                icons["race"] = f"{base_url}races/race-{race_id}.jpg"
                break

        return icons
