from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from data_exporter import DataExporter

class PDFExporter(DataExporter):
    """Export data as a table to PDF."""
    def save(self, data, filepath: str):
        # Normalize data
        if isinstance(data, dict):
            # Single Pokémon → convert to table with two columns
            table_data = [["Field", "Value"]] + [[k, str(v)] for k, v in data.items()]
        elif isinstance(data, list):
            # Multiple Pokémon
            headers = list(data[0].keys())
            rows = [[str(row[h]) for h in headers] for row in data]
            table_data = [headers] + rows
        else:
            table_data = [["Value"], [str(data)]]

        # Create PDF doc
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        styles = getSampleStyleSheet()
        elements = []

        # Title
        elements.append(Paragraph("Pokemon Data Report", styles["Title"]))
        elements.append(Spacer(1, 12))

        # Table
        table = Table(table_data, repeatRows=1)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4CAF50")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),                 
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 12),
            ("FONTSIZE", (0, 1), (-1, -1), 10),
            ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),
        ]))
        elements.append(table)

        doc.build(elements)
