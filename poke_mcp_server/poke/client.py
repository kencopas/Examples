from requests import Session, Response
from config import settings


class PokeClient:
    def __init__(self):
        self.base_url = str(settings.POKE_API).rstrip("/")
        self.session = self._get_authenticated_session()

    def _get_authenticated_session(self) -> Session:
        """Creates an authenticated session for our service API."""
        session = Session()
        session.headers.update(
            {
                "Authorization": f"Bearer {settings.POKE_PAT.get_secret_value()}",
                "Content-Type": "application/json",
            }
        )
        return session

    def get(self, endpoint: str, **params) -> Response:
        """Makes a GET request using the base url and provided endpoint."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return self.session.get(url, params=params)

    def list_pokemon(self, offset: int, limit: int) -> dict:
        response = self.get("pokemon", limit=limit, offset=offset)
        data = response.json()
        return data

    def get_pokemon(self, name: str) -> dict:
        response = self.get(f"pokemon/{name}")
        data = response.json()
        return data
