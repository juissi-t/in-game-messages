import pytest
import requests

from in_game_messages.planets_api import Game, PlanetsApi, PlanetsError


def test_login(planets_api):
    planets_api.documents["login"] = {"success": True, "apikey": "key"}
    assert PlanetsApi.login("user", "pass").api_key == "key"
    assert planets_api.calls == [("login", {"username": "user", "password": "pass"})]


def test_login_without_api_key(planets_api):
    planets_api.documents["login"] = {"success": True}
    with pytest.raises(PlanetsError):
        PlanetsApi.login("user", "pass")


def test_get_running_games(planets_api):
    planets_api.documents["account/mygames"] = {
        "games": [
            {
                "game": {"id": 1, "name": "One", "statusname": "Running"},
                "player": {"id": 11},
            },
            {
                "game": {"id": 2, "name": "Two", "statusname": "Finished"},
                "player": {"id": 12},
            },
        ]
    }
    assert PlanetsApi("key").get_running_games() == [Game("1", "One", "11")]


def test_get_player_ids(planets_api):
    # Several players might have the same race
    planets_api.documents["game/loadinfo"] = {
        "players": [{"id": 1, "raceid": 12}, {"id": 2, "raceid": 12}]
    }
    assert PlanetsApi("key").get_player_ids("1234") == ["1", "2"]


def test_get_activity(planets_api):
    planets_api.documents["account/ingameactivity"] = {"activity": [{"id": 1}]}
    assert PlanetsApi("key").get_activity("1234", "2") == [{"id": 1}]


def test_error_document(planets_api):
    planets_api.documents["account/mygames"] = {
        "success": False,
        "error": "Something failed\r\n   at Some.Stack.Trace()",
    }
    with pytest.raises(PlanetsError) as excinfo:
        PlanetsApi("key").get_running_games()
    assert str(excinfo.value) == "planets.nu returned an error: Something failed"


@pytest.mark.parametrize(
    ("status_code", "content"), [(500, b"{}"), (200, b"<html>Maintenance</html>")]
)
def test_invalid_response(monkeypatch, status_code, content):
    def mock_post(*args, **kwargs):
        response = requests.Response()
        response.status_code = status_code
        response._content = content
        return response

    monkeypatch.setattr(requests, "post", mock_post)
    with pytest.raises(PlanetsError):
        PlanetsApi("key").get_running_games()


def test_connection_error(monkeypatch):
    def mock_post(*args, **kwargs):
        raise requests.ConnectionError("No route to host")

    monkeypatch.setattr(requests, "post", mock_post)
    with pytest.raises(PlanetsError, match="No route to host"):
        PlanetsApi("key").get_running_games()
