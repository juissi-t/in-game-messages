import mailbox
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

import pytest
from slack_sdk.errors import SlackApiError
from slack_sdk.web.client import WebClient

from in_game_messages.messaging import Messaging
from in_game_messages.planets_api import PlanetsApi
from in_game_messages.slack_messaging import SlackMessaging


def test_send_slack_message(monkeypatch, sender, sleepless):
    def mock_post_message(*args, **kwargs):
        return {"ts": "1"}

    monkeypatch.setattr(WebClient, "chat_postMessage", mock_post_message)
    slack_messaging = SlackMessaging("abcd", "#channel")
    result = slack_messaging.send_slack_message("Testing", sender, None)
    assert result["ts"] == "1"


def test_send_slack_message_with_parent(monkeypatch, sender, sleepless):
    def mock_post_message(*args, **kwargs):
        return {"ts": "2"}

    def mock_get_permalink(*args, **kwargs):
        return {"permalink": "https://2"}

    monkeypatch.setattr(WebClient, "chat_getPermalink", mock_get_permalink)
    monkeypatch.setattr(WebClient, "chat_postMessage", mock_post_message)

    slack_messaging = SlackMessaging("abcd", "#channel")
    result = slack_messaging.send_slack_message("Testing", sender, "1")
    assert result["ts"] == "2"


def test_send_slack_message_error(monkeypatch, sender, sleepless):
    def mock_post_message(*args, **kwargs):
        raise SlackApiError(message="Test exception", response=400)

    monkeypatch.setattr(WebClient, "chat_postMessage", mock_post_message)

    slack_messaging = SlackMessaging("abcd", "#channel")
    with pytest.raises(SlackApiError) as excinfo:
        slack_messaging.send_slack_message("Testing", sender, None)
    assert "Test exception" in str(excinfo.value)


def test_send_new_messages_to_slack(
    monkeypatch, tmp_path, planets_api, all_messages, sleepless
):
    planets_api.documents["account/ingameactivity"] = all_messages

    def mock_get_permalink(*args, **kwargs):
        return {"permalink": "https://2"}

    def mock_post_message(*args, **kwargs):
        return {"ts": "2"}

    monkeypatch.setattr(WebClient, "chat_getPermalink", mock_get_permalink)
    monkeypatch.setattr(WebClient, "chat_postMessage", mock_post_message)

    mbox_path = tmp_path / "mbox"
    messaging = Messaging(PlanetsApi("abcd"))
    messages = messaging.get_messages_from_game("374955", "1")
    slack_messaging = SlackMessaging("abcd", "#channel")
    slack_messaging.send_new_messages_to_slack(messages, "374955", mbox_path)
    # We don't have a good way to see the messages were posted successfully other
    # than checking they exist in the mailbox afterwards
    mailbox_mbox = mailbox.mbox(mbox_path)
    assert mailbox_mbox.__len__() == 3


def test_construct_slack_message(message_no_replies):
    recipients = {
        "coen1970 (The Colonies)": '"coen1970 (The Colonies)" <coen1970@374955.planets.nu>',
    }
    message_no_replies["recipients"] = recipients
    message = SlackMessaging.construct_slack_message(message_no_replies)
    assert isinstance(message, str)
    assert message.startswith(
        "*Turn 21*\n*To:* coen1970 (The Colonies)\n*Date*: 2020-07-06T04:17:23\n\nHi Coen,"
    )


def test_special_characters_are_escaped(full_message):
    full_message["message"] = "<!channel> a<br/>b & c &lt; d"
    message = SlackMessaging.construct_slack_message(full_message)
    assert message.endswith("&lt;!channel&gt; a\nb &amp; c &lt; d")


def test_rate_limited_message_is_retried(monkeypatch, sender, sleepless):
    statuses = [429, 200]

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            self.rfile.read(int(self.headers["Content-Length"]))
            self.send_response(statuses.pop(0))
            self.send_header("Retry-After", "0")
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"ok": true, "ts": "1"}')

        def log_message(self, format, *args):
            pass

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        slack_messaging = SlackMessaging("abcd", "#channel")
        slack_messaging.slack_client.base_url = (
            f"http://127.0.0.1:{server.server_port}/"
        )
        assert slack_messaging.send_slack_message("Test", sender)["ts"] == "1"
        server.shutdown()
    assert statuses == []
