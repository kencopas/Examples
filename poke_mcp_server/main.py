import json
import logging
from poke.service import get_taller_pokemon, list_pokemon


def main():
    # pokemon = get_taller_pokemon("snorlax", "charizard")
    # logging.info(f"Of snorlax and charizard, {pokemon} is taller!")
    logging.info(json.dumps(list_pokemon(40, 1)))


if __name__ == "__main__":
    main()
