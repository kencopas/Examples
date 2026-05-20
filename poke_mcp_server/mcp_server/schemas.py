from typing import List
from pydantic import BaseModel, Field


class GetPokemonRequest(BaseModel):
    name: str = Field(description="The name of the Pokemon")


class PokemonFilters(BaseModel):
    offset: int = Field(description="The start index of the requested listing")
    limit: int = Field(description="The number of pokemon for the requested listing")


class GetTallerPokemonRequest(BaseModel):
    name1: str = Field(description="The name of the first Pokemon in the comparison")
    name2: str = Field(description="The name of the second Pokemon in the comparison")


class PokemonInfo(BaseModel):
    id: int
    name: str
    height: int
    weight: int


class PokemonList(BaseModel):
    filters: PokemonFilters
    results: List[PokemonInfo]
