from poke_api_importer import PokeAPIImporter
from csv_importer import CSVImporter
from csv_exporter import CSVExporter
from txt_exporter import TXTExporter
from pdf_exporter import PDFExporter

class Executor:
    """Handles running chosen importer and exporter."""
    def __init__(self):
        self.importers = {
            "api": PokeAPIImporter(),
            "csv": CSVImporter()
        }
        self.exporters = {
            "csv": CSVExporter(),
            "txt": TXTExporter(),
            "pdf": PDFExporter()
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
        print(f"Data transferred from {input_choice} → {output_choice} ({destination})")
