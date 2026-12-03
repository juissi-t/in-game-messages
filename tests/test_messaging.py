from datetime import UTC, datetime
from email.utils import getaddresses

import pytest

from in_game_messages.messaging import (
    Messaging,
    email_from_name,
    icon_url,
    parse_message,
)
from in_game_messages.models import Sender
from in_game_messages.planets_api import PlanetsApi


def test_get_messages_from_game(planets_api, all_messages):
    planets_api.documents["account/ingameactivity"] = all_messages
    messages = Messaging(PlanetsApi("abcd")).get_messages_from_game("1234", "2")
    assert len(messages) == 2
    assert planets_api.calls == [
        (
            "account/ingameactivity",
            {"apikey": "abcd", "gameid": "1234", "playerid": "2"},
        )
    ]


def test_get_messages_from_game_no_messages(planets_api):
    planets_api.documents["account/ingameactivity"] = {}
    assert Messaging(PlanetsApi("abcd")).get_messages_from_game("1234", "2") == []


def test_get_all_messages_from_game(planets_api, all_messages):
    planets_api.documents["game/loadinfo"] = {"players": [{"id": 2}, {"id": 11}]}
    planets_api.documents["account/ingameactivity"] = all_messages
    messages = Messaging(PlanetsApi("abcd")).get_all_messages_from_game("1234")
    # After deduping the list, we should have just two messages left
    assert len(messages) == 2


def test_parse_message(message_no_replies):
    message = parse_message(message_no_replies)
    assert message.msgid == "<4847926.0@374955.planets.nu>"
    assert message.date == datetime(2020, 7, 6, 4, 17, 23, tzinfo=UTC)
    assert message.iso_date == message_no_replies["dateadded"]
    assert message.text.startswith("Hi Coen,\n\nEarly message")
    assert message.sender == Sender(
        name="tom n (The Lizards)",
        email='"tom n (The Lizards)" <tomn@374955.planets.nu>',
        icon_url="https://mobile.planets.nu/img/races/race-2.jpg",
    )
    assert message.recipients == {
        "coen1970 (The Colonies)": (
            '"coen1970 (The Colonies)" <coen1970@374955.planets.nu>'
        )
    }
    assert message.thread_topic == "Turn 21"
    assert message.parent_msgid is None
    assert not message.is_from_game


def test_parse_message_with_reply(message_with_reply):
    message = parse_message(message_with_reply)
    (reply,) = message.replies
    assert message.is_from_game
    assert message.recipients == {
        "Leshy Sector": '"Leshy Sector" <LeshySector@374955.planets.nu>'
    }
    assert reply.parent_msgid == message.msgid
    assert reply.thread_topic == message.thread_topic == "Turn 4"
    assert message.thread_index == "AdZAbj23ui+pCroMkYwvKHLiyERMhA=="
    assert reply.thread_index == "AdZAbj23ui+pCroMkYwvKHLiyERMhAADorox"


def test_replies_are_sorted(message_with_reply):
    (reply,) = message_with_reply["_replies"]
    message_with_reply["_replies"].append(
        {**reply, "id": 1, "dateadded": "2020-06-12T05:00:00"}
    )
    message = parse_message(message_with_reply)
    assert [reply.id for reply in message.replies] == [1, 4800693]


def test_message_with_null_values(message_no_replies):
    message_no_replies.update(targetname=None, _replies=None)
    message = parse_message(message_no_replies)
    assert message.replies == []
    assert list(message.recipients) == ["tom n (The Lizards)"]


@pytest.mark.parametrize(
    ("name", "email"),
    [
        ("foo (The Feds)", '"foo (The Feds)" <foo@1234.planets.nu>'),
        ("a, b (The Feds)", '"a, b (The Feds)" <ab@1234.planets.nu>'),
        ('a"b', '"a\\"b" <ab@1234.planets.nu>'),
    ],
)
def test_email_from_name(name, email):
    assert email_from_name(name, 1234) == email
    # Mail clients must find the same name and only one address
    assert len(getaddresses([email])) == 1
    assert getaddresses([email])[0][0] == name


@pytest.mark.parametrize(
    ("name", "url"),
    [
        ("foo (The Lizards)", "https://mobile.planets.nu/img/races/race-2.jpg"),
        ("foo", "https://profiles2.planets.nu/5635"),
        (
            "Leshy Sector",
            "https://mobile.planets.nu/img/ui/league-logo-400-drop.png",
        ),
    ],
)
def test_icon_url(message_no_replies, name, url):
    assert icon_url({**message_no_replies, "sourcename": name}) == url
