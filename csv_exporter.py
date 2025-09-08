
import csv
from data_exporter import DataExporter

class CSVExporter(DataExporter):
    """Export data as comma-separated CSV."""
    def save(self, data, filepath: str):
        if isinstance(data, dict):
            data = [data]  # wrap single dict
        with open(filepath, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
