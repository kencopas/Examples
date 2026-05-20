from .server import mcp
from .schemas import (
    GetPokemonRequest,
    PokemonFilters,
    GetTallerPokemonRequest,
    PokemonInfo,
    PokemonList,
)
from poke.service import get_pokemon, get_taller_pokemon, list_pokemon


@mcp.tool(title="Get Pokemon Info")
def get_pokemon_tool(request: GetPokemonRequest):
    """Retrieves the info for a pokemon by name."""
    return get_pokemon(request.name)


@mcp.tool(title="List Pokemon")
def list_pokemon_tool():
    """Retrieves a paginated list of pokemon."""
    return list_pokemon()


@mcp.tool(title="Get Taller Pokemon")
def get_taller_pokemon_tool():
    """Compares the height of two pokemon, returns the taller pokemon"""
    return get_taller_pokemon()
