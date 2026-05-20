from .client import PokeClient

client = PokeClient()


def list_pokemon(offset: int = 0, limit: int = 20) -> list[dict]:
    output = client.list_pokemon(offset=offset, limit=limit)
    results = output.get("results", [])
    return results


def get_pokemon(name: str) -> dict:
    output = client.get_pokemon(name)
    return output


def get_taller_pokemon(poke1: str, poke2: str) -> str:
    """Compares the height of two pokemon, returns the name of the taller pokemon."""
    info1 = client.get_pokemon(poke1)
    info2 = client.get_pokemon(poke2)

    if info1.get("height") > info2.get("height"):
        return poke1
    else:
        return poke2
