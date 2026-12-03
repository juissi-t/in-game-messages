import json

import discord
import pytest
import requests

from in_game_messages.discord_webhook import DiscordWebhook
from in_game_messages.mbox import Mbox
from in_game_messages.outbox import Outbox

TOKEN = "a" * 68
PATH = f"/webhooks/123456789012345678/{TOKEN}"
URL = f"https://discord.com/api{PATH}"


@pytest.fixture
def outbox(messages, tmp_path):
    return Outbox(messages, tmp_path / "mbox")


@pytest.fixture
def sent(monkeypatch, sleepless):
    """Embeds sent to the fake webhook."""
    embeds = []

    def request(self, method, url, data, timeout, **kwargs):
        assert url.endswith(PATH)
        assert timeout == 30
        payload = json.loads(data)
        embeds.extend(payload["embeds"])
        response = requests.Response()
        response.status_code = 200
        response.headers["Content-Type"] = "application/json"
        response._content = json.dumps(
            {
                "id": str(len(embeds)),
                "channel_id": "10",
                "author": {
                    "id": "1",
                    "username": "webhook",
                    "discriminator": "0000",
                    "avatar": None,
                },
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
        ).encode()
        return response

    monkeypatch.setattr(requests.Session, "request", request)
    return embeds


def test_send(sent, outbox, tmp_path):
    DiscordWebhook(URL).send(outbox)
    assert [embed["title"] for embed in sent] == [
        "***Turn 4***",
        "***Turn 5***",
        "***Turn 21***",
    ]
    assert [embed.get("footer", {}).get("text") for embed in sent] == [
        None,
        "Reply to Leshy Sector (turn 4): pysh has been dropped from The Horwasp Plague "
        "after missing three turns.",
        None,
    ]
    assert list(Mbox(tmp_path / "mbox").get_message_ids().values()) == ["1", "2", "3"]


def test_game_name_is_shown(sent, outbox):
    DiscordWebhook(URL, show_game_name=True).send(outbox)
    assert sent[0]["title"] == "***Leshy Sector - Turn 4***"


def test_long_message_is_split(sent, outbox, messages):
    messages[1].text = "a" * 5000
    DiscordWebhook(URL).send(outbox)
    assert [len(embed["description"]) for embed in sent[2:]] == [4096, 904]


def test_invalid_url(outbox):
    with pytest.raises(discord.InvalidArgument):
        DiscordWebhook("https://example.com").send(outbox)


def test_connection_error_does_not_reveal_url(monkeypatch, sleepless, outbox):
    def request(self, method, url, **kwargs):
        raise requests.ConnectionError(f"Max retries exceeded with url: {url}")

    monkeypatch.setattr(requests.Session, "request", request)
    with pytest.raises(discord.DiscordException) as excinfo:
        DiscordWebhook(URL).send(outbox)
    assert TOKEN not in str(excinfo.getrepr(chain=True, showlocals=False))
