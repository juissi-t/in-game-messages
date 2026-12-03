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
