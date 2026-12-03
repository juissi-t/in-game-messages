from email.utils import getaddresses

import pytest

from in_game_messages.messaging import Messaging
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


def test_message_with_null_values(planets_api, message_no_replies):
    message_no_replies.update(targetname=None, _replies=None)
    planets_api.documents["account/ingameactivity"] = {"activity": [message_no_replies]}
    (message,) = Messaging(PlanetsApi("abcd")).get_messages_from_game("1234", "2")
    assert message["replies"] == []
    assert list(message["recipients"]) == ["tom n (The Lizards)"]


def test_get_message_participants(message_no_replies):
    messaging = Messaging(PlanetsApi("abcd"))
    participants = messaging.get_message_participants(message_no_replies)
    assert len(participants) == 2
    assert isinstance(participants, dict)
    assert "coen1970 (The Colonies)" in participants
    assert (
        participants["coen1970 (The Colonies)"]
        == '"coen1970 (The Colonies)" <coen1970@374955.planets.nu>'
    )


def test_get_system_message_participants(message_with_reply):
    messaging = Messaging(PlanetsApi("abcd"))
    participants = messaging.get_message_participants(message_with_reply)
    assert len(participants) == 1
    assert isinstance(participants, dict)
    assert "Leshy Sector" in participants
    assert (
        participants["Leshy Sector"] == '"Leshy Sector" <LeshySector@374955.planets.nu>'
    )


@pytest.mark.parametrize(
    ("name", "email"),
    [
        ("foo (The Feds)", '"foo (The Feds)" <foo@1234.planets.nu>'),
        ("a, b (The Feds)", '"a, b (The Feds)" <ab@1234.planets.nu>'),
        ('a"b', '"a\\"b" <ab@1234.planets.nu>'),
    ],
)
def test_email_from_name(name, email):
    assert Messaging.email_from_name(name, "1234") == email
    # Mail clients must find the same name and only one address
    assert len(getaddresses([email])) == 1
    assert getaddresses([email])[0][0] == name


def test_construct_msg_id(message_no_replies):
    msg_id = Messaging.construct_msg_id(message_no_replies)
    assert msg_id == "<4847926.0@374955.planets.nu>"


def test_construct_outlook_thread_index(message_with_reply):
    messaging = Messaging(PlanetsApi("abcd"))
    thread_index = messaging.construct_outlook_thread_index(message_with_reply)
    assert thread_index == "AdZAbj23ui+pCroMkYwvKHLiyERMhA=="
    reply = message_with_reply["_replies"][0]
    reply_thread_index = messaging.construct_outlook_thread_index(reply, thread_index)
    assert reply_thread_index == "AdZAbj23ui+pCroMkYwvKHLiyERMhAADorox"


def test_icon_from_message(message_no_replies):
    icons = Messaging.icon_from_message(message_no_replies)
    assert len(icons) == 3
    assert (
        icons["league"] == "https://mobile.planets.nu/img/ui/league-logo-400-drop.png"
    )
    assert icons["player"] == "https://profiles2.planets.nu/5635"
    assert icons["race"] == "https://mobile.planets.nu/img/races/race-2.jpg"
