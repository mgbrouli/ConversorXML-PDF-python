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
        if y < 60:
            c.showPage()
            c.setFont("Helvetica", 9)
            y = height - 40

        c.rect(35, y - 12, width - 70, 14, stroke=1, fill=0)
        c.drawString(40, y -10 , f"{tag}: {value[:100]}")

        y -= 18

    c.save()