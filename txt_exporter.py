from data_exporter import DataExporter

class TXTExporter(DataExporter):
    """Export data as tab-separated TXT."""
    def save(self, data, filepath: str):
        if isinstance(data, dict):  
            # Single Pokémon
            lines = [f"{k}\t{v}" for k, v in data.items()]
        elif isinstance(data, list):  
            # Multiple Pokémon
            keys = data[0].keys()
            lines = ["\t".join(keys)]
            for row in data:
                lines.append("\t".join([str(row[k]) for k in keys]))
        else:
            lines = [str(data)]

        with open(filepath, "w") as file:
            file.write("\n".join(lines))
