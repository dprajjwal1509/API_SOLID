import csv
from data_importer import DataImporter

class CSVImporter(DataImporter):
    """Load Pokémon-like data from a CSV file."""
    def load(self, filepath: str):
        with open(filepath, newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)
