import requests
import csv
from abc import ABC, abstractmethod


# ---------- Base Importer ----------
class DataImporter(ABC):
    """Abstract base for data importers."""
    @abstractmethod
    def load(self, source: str):
        pass


# ---------- API Importer ----------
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
                "abilities": ", ".join(
                    [a["ability"]["name"] for a in poke_data.get("abilities", [])]
                )
            })
        return results


# ---------- Base Exporter ----------
class DataExporter(ABC):
    """Abstract base for data exporters."""
    @abstractmethod
    def save(self, data, filepath: str):
        pass


# ---------- CSV Exporter ----------
class CSVExporter(DataExporter):
    """Export data as comma-separated CSV."""
    def save(self, data, filepath: str):
        if isinstance(data, dict):
            data = [data]  # wrap single dict
        with open(filepath, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)


# ---------- Executor ----------
class Executor:
    """Handles running chosen importer and exporter."""
    def __init__(self):
        self.importers = {
            "api": PokeAPIImporter()
        }
        self.exporters = {
            "csv": CSVExporter()
        }

    def run(self, input_choice: str, output_choice: str, source: str, destination: str):
        importer = self.importers.get(input_choice)
        exporter = self.exporters.get(output_choice)

        if not importer:
            raise ValueError(f"Unknown input source: {input_choice}")
        if not exporter:
            raise ValueError(f"Unknown output format: {output_choice}")

        data = importer.load(source)
        exporter.save(data, destination)
        print("Data transferred from {input_choice} → {output_choice} ({destination})")


# ---------- Main ----------
if __name__ == "__main__":
    runner = Executor()

    print("Fetching top 10 Pokémon from API and saving to CSV...")
    source = "https://pokeapi.co/api/v2/pokemon?limit=10"
    destination = "top10_pokemon.csv"

    runner.run("api", "csv", source, destination)
