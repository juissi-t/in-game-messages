import json
from typing import Any

import discord
import pytest
from discord.http import HTTPClient

from in_game_messages.discord_messaging import DiscordMessaging
from in_game_messages.mbox import Mbox
from in_game_messages.messaging import Messaging
from in_game_messages.planets_api import PlanetsApi

CHANNEL_ID = 10
GUILD_ID = 20
USER = {"id": "1", "username": "bot", "discriminator": "0", "avatar": None}


class FakeResponse:
    def __init__(self, status):
        self.status = status
        self.reason = "fake"


class FakeDiscord:
    """Respond to Discord REST API calls made by Pycord."""

    def __init__(self):
        self.next_id = 100
        self.channel_type = 0
        # Channel or thread ID -> sent messages
        self.sent = {CHANNEL_ID: []}
        self.threads = {}
        self.thread_members = []

    async def request(self, route, *, files=None, form=None, **kwargs):
        path = route.url.split("/v10")[1]
        match route.method, path.strip("/").split("/"):
            case "GET", ["users", "@me"]:
                return USER
            case "GET", ["channels", channel_id] if int(channel_id) == CHANNEL_ID:
                return self.channel()
            case "GET", ["guilds", _]:
                return self.guild()
            case "POST", ["channels", channel_id, "messages"] if (
                int(channel_id) in self.sent
            ):
                return self.send(int(channel_id), kwargs["json"])
            case "GET", ["channels", channel_id, "messages", message_id]:
                for message in self.sent[int(channel_id)]:
                    if message["id"] == message_id:
                        return message
            case "POST", ["channels", _, "messages", message_id, "threads"]:
                return self.create_thread(int(message_id), kwargs["json"])
            case "PUT", ["channels", thread_id, "thread-members", user_id]:
                self.thread_members.append((int(thread_id), int(user_id)))
                return None
        response: Any = FakeResponse(404)
        raise discord.NotFound(response, {"code": 0, "message": path})

    def channel(self):
        return {
            "id": str(CHANNEL_ID),
            "guild_id": str(GUILD_ID),
            "type": self.channel_type,
            "name": "planets",
            "position": 0,
            "permission_overwrites": [],
        }

    @staticmethod
    def guild():
        return {"id": str(GUILD_ID), "name": "Guild", "roles": [], "emojis": []}

    def send(self, channel_id, payload):
        message = {
            "id": str(self.next_id),
            "channel_id": str(channel_id),
            "author": USER,
            "content": "",
            "timestamp": "2026-01-01T00:00:00+00:00",
            "edited_timestamp": None,
            "tts": False,
            "mention_everyone": False,
            "mentions": [],
            "mention_roles": [],
            "attachments": [],
            "embeds": payload["embeds"],
            "pinned": False,
            "type": 0,
        }
        self.next_id += 1
        self.sent[channel_id].append(message)
        return message

    def create_thread(self, message_id, payload):
        self.threads[message_id] = payload["name"]
        self.sent[message_id] = []
        return {
            "id": str(message_id),
            "parent_id": str(CHANNEL_ID),
            "guild_id": str(GUILD_ID),
            "type": 11,
            "name": payload["name"],
            "thread_metadata": {
                "archived": False,
                "auto_archive_duration": 1440,
                "archive_timestamp": "2026-01-01T00:00:00+00:00",
                "locked": False,
            },
        }

    def texts(self, channel_id):
        return [m["embeds"][0]["description"] for m in self.sent[channel_id]]


@pytest.fixture
def fake_discord(monkeypatch, sleepless):
    fake = FakeDiscord()

    async def request(self, route, **kwargs):
        # Make sure the payload can be sent
        json.dumps(kwargs.get("json"))
        return await fake.request(route, **kwargs)

    monkeypatch.setattr(HTTPClient, "request", request)
    return fake


@pytest.fixture
def messages(planets_api, all_messages):
    planets_api.documents["account/ingameactivity"] = all_messages
    return Messaging(PlanetsApi("abcd")).get_messages_from_game("374955", "1")


@pytest.fixture
def send(tmp_path):
    def send(messages, user_ids=None):
        discord_messaging = DiscordMessaging("token", CHANNEL_ID, user_ids)
        discord_messaging.send_new_messages_to_discord(
            messages, "374955", tmp_path / "mbox"
        )
        return Mbox(tmp_path / "mbox").get_message_ids()

    return send


def test_send_new_messages(fake_discord, messages, send):
    ids = send(messages, [7, 8])
    assert len(fake_discord.sent[CHANNEL_ID]) == 2
    # The first message has a reply, which is sent to a thread
    assert fake_discord.threads == {100: "Turn 4 - Leshy Sector"}
    assert fake_discord.texts(100) == ["One down, two to go :)"]
    assert fake_discord.thread_members == [(100, 7), (100, 8)]
    assert list(ids.values()) == ["100", "100", "102"]


def test_messages_are_sent_once(fake_discord, messages, send):
    send(messages)
    send(messages)
    assert len(fake_discord.sent[CHANNEL_ID]) == 2
    assert len(fake_discord.sent[100]) == 1


def test_new_reply_to_existing_thread(fake_discord, messages, send):
    send(messages)
    reply = messages[0]["replies"][0]
    messages[0]["replies"].append(
        {
            **reply,
            "msgid": "<new>",
            "message": "New",
            "dateadded": "2021-01-01T00:00:00",
        }
    )
    send(messages)
    assert fake_discord.texts(100) == ["One down, two to go :)", "New"]
    assert len(fake_discord.threads) == 1


def test_reply_to_message_deleted_from_discord(fake_discord, messages, send):
    replies, messages[0]["replies"] = messages[0]["replies"], []
    send(messages)
    fake_discord.sent[CHANNEL_ID].clear()
    messages[0]["replies"] = replies
    ids = send(messages)
    assert fake_discord.threads == {}
    assert replies[0]["msgid"] not in ids


def test_reply_to_message_without_discord_id(fake_discord, messages, send, tmp_path):
    # The mailbox might have been created by exporting messages
    Mbox(tmp_path / "mbox").save_email_message(messages[0])
    send(messages)
    assert len(fake_discord.sent[CHANNEL_ID]) == 1
    assert fake_discord.threads == {}


def test_spam_is_not_sent(fake_discord, messages, send):
    messages[0]["replies"] = []
    messages[0]["message"] = "foo joined the game in slot 1"
    assert len(send(messages)) == 1


def test_unknown_channel_fails(fake_discord, messages, tmp_path):
    discord_messaging = DiscordMessaging("token", 99)
    with pytest.raises(discord.NotFound):
        discord_messaging.send_new_messages_to_discord(messages, "1", tmp_path / "mbox")


def test_wrong_channel_type_fails(fake_discord, messages, send):
    fake_discord.channel_type = 2
    with pytest.raises(discord.InvalidArgument):
        send(messages)


def test_construct_discord_message(full_message):
    (embed,) = DiscordMessaging.construct_discord_messages(full_message)
    document = embed.to_dict()
    assert document["title"] == "***Turn 21***"
    assert document["description"].startswith("Hi Coen,\n\nEarly message")
    assert document["author"] == {
        "name": "tom n (The Lizards)",
        "icon_url": "https://2",
    }
    assert document["fields"][0]["value"] == "coen1970 (The Colonies)"
    # Times are in UTC regardless of the local time zone
    assert document["timestamp"] == "2020-07-06T04:17:23+00:00"


def test_long_message_is_split(full_message):
    full_message["message"] = "a" * 4096 + "b" * 10
    first, second = DiscordMessaging.construct_discord_messages(full_message)
    assert first.description == "a" * 4096
    assert second.description == "b" * 10


@pytest.mark.parametrize(("race", "icon"), [(None, "https://3"), ("", "https://3")])
def test_player_icon(full_message, race, icon):
    full_message["sender"]["icons"].update(race=race, player="https://3")
    (embed,) = DiscordMessaging.construct_discord_messages(full_message)
    assert embed.to_dict()["author"]["icon_url"] == icon
