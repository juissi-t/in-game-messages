"""Client for the planets.nu API."""

import logging
from dataclasses import dataclass
from typing import Self

import requests

BASE_URL = "https://api.planets.nu"
TIMEOUT_SECONDS = 30

logger = logging.getLogger(__name__)


class PlanetsError(Exception):
    """Raised when a planets.nu API call fails."""


@dataclass(frozen=True)
class Game:
    """A game, and the ID of the player whose API key was used to fetch it."""

    id: str
    name: str
    player_id: str


class PlanetsApi:
    """A class to call the planets.nu API."""

    def __init__(self, api_key: str) -> None:
        """Class constructor."""
        self.api_key = api_key

    @classmethod
    def login(cls, username: str, password: str) -> Self:
        """Log in using username and password."""
        document = cls._post("login", {"username": username, "password": password})
        if "apikey" not in document:
            raise PlanetsError("planets.nu didn't return an API key")
        logger.info("Login to planets.nu successful.")
        return cls(document["apikey"])

    def get_running_games(self) -> list[Game]:
        """Return running games of the user."""
        document = self._post("account/mygames", {"apikey": self.api_key})
        return [
            Game(
                id=str(game["game"]["id"]),
                name=game["game"]["name"],
                player_id=str(game["player"]["id"]),
            )
            for game in document.get("games", [])
            if game["game"]["statusname"] == "Running"
        ]

    def get_player_ids(self, game_id: str) -> list[str]:
        """Return IDs of all players in a game.

        These are the same as race IDs only in games with one player for each race.
        """
        payload = {"apikey": self.api_key, "gameid": game_id}
        document = self._post("game/loadinfo?version=1", payload)
        return [str(player["id"]) for player in document.get("players", [])]

    def get_activity(self, game_id: str, player_id: str) -> list[dict]:
        """Return in-game messages visible to a player."""
        payload = {"apikey": self.api_key, "gameid": game_id, "playerid": player_id}
        document = self._post("account/ingameactivity", payload)
        return document.get("activity", [])

    @staticmethod
    def _post(path: str, payload: dict) -> dict:
        """Call the API and return the response document."""
        try:
            resp = requests.post(
                f"{BASE_URL}/{path}", data=payload, timeout=TIMEOUT_SECONDS
            )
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
