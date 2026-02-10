from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os

def generate_pdf(data, output_path):
    c = canvas.Canvas(output_path, pageCompression=A4)
    width, height = A4

    y = height - 40
    c.setFont("Helvetica", 10)

    c.drawString(40, y, "XML CONVERTIDO PARA PDF")
    y -= 30

    for tag, value in data:
        if y < 40:
            c.showPage()
            c.setFont("Helvetica", 10)
            y = height - 40

        line = f"{tag}: {value}"
        c.drawString(40, y, license[:120])
        y -= 14

    c.save()