from dataclasses import replace

import pytest

from in_game_messages.outbox import Outbox, UnsentMessage


@pytest.fixture
def mbox_path(tmp_path):
    return tmp_path / "mbox"


def test_unsent(messages, mbox_path):
    first, second = messages
    outbox = Outbox(messages, mbox_path)
    sent = []
    for unsent in outbox.unsent():
        sent.append(unsent)
        outbox.mark_sent(unsent.message, f"id-{len(sent)}")
    assert sent == [
        UnsentMessage(first),
        UnsentMessage(first.replies[0], first, "id-1"),
        UnsentMessage(second),
    ]
    assert list(outbox.unsent()) == []


def test_sent_messages_are_stored(messages, mbox_path):
    first, second = messages
    Outbox(messages, mbox_path).mark_sent(first, "id-1")
    assert list(Outbox(messages, mbox_path).unsent()) == [
        UnsentMessage(first.replies[0], first, "id-1"),
        UnsentMessage(second),
    ]


@pytest.mark.parametrize(
    "text", ["foo joined the game in slot 1", "foo earned the award Bar"]
)
def test_spam_is_not_sent(messages, mbox_path, text):
    message = messages[0]
    message.text = text
    # Players have commented the message
    assert len(list(Outbox([message], mbox_path).unsent())) == 2
    message.replies = []
    assert list(Outbox([message], mbox_path).unsent()) == []


def test_thread_of_message_marked_as_sent(messages, mbox_path):
    message = messages[0]
    first = message.replies[0]
    second = replace(first, msgid="<second>")
    message.replies.append(second)
    outbox = Outbox([message], mbox_path)
    outbox.mark_sent(message)
    unsent = outbox.unsent()
    assert next(unsent) == UnsentMessage(first, message, None)
    outbox.mark_sent(first, "id-1")
    # The first reply starts a thread, also when continuing later
    assert next(unsent) == UnsentMessage(second, message, "id-1")
    assert list(Outbox([message], mbox_path).unsent()) == [
        UnsentMessage(second, message, "id-1")
    ]
