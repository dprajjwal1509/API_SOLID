import requests
from data_importer import DataImporter

class PokeAPIImporter(DataImporter):
    """Fetch top 10 Pokémon from the PokeAPI (Task 1)."""
    def load(self, url: str):
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        results = []
        for pokemon in data.get("results", []):
            poke_data = requests.get(pokemon["url"]).json()
            results.append({
                "name": poke_data.get("name"),
                "id": poke_data.get("id"),
                "height": poke_data.get("height"),
                "weight": poke_data.get("weight"),
                "base_experience": poke_data.get("base_experience"),
                "abilities": ", ".join(
                    [a["ability"]["name"] for a in poke_data.get("abilities", [])]
                )
            })
        return results