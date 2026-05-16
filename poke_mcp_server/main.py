import logging
from poke.service import get_taller_pokemon


def main():
    pokemon = get_taller_pokemon("snorlax", "charizard")
    logging.info(f"Of snorlax and charizard, {pokemon} is taller!")


if __name__ == "__main__":
    main()
