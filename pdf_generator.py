from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_pdf(data, output_path):
    c = canvas.Canvas(output_path, pagesize=A4)
    w, h = A4

    y = h - 40

    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, "Documento XML convertido para PDF")
    y -= 30

    c.setFont("Helvetica-Bold", 10)
    c.drawString(40, y, "Emitente")
    y -= 15
    c.setFont("Helvetica", 9)
    c.drawString(40, y, f"Nome: {data['emitente']['nome']}")
    y -= 12
    c.drawString(40, y, f"CNPJ: {data['emitente']['cnpj']}")
    y -= 20

    c.setFont("Helvetica-Bold", 10)
    c.drawString(40, y, "Destinatário")
    y -= 15
    c.setFont("Helvetica", 9)
    c.drawString(40, y, f"Nome: {data['destinatario']['nome']}")
    y -= 12
    c.drawString(40, y, f"CNPJ: {data['destinatario']['cnpj']}")
    y -= 20

    c.setFont("Helvetica-Bold", 10)
    c.drawString(40, y, "Itens")
    y -= 15

    c.setFont("Helvetica", 9)
    for item in data["itens"]:
        if y < 60:
            c.showPage()
            c.setFont("Helvetica", 9)
            y = h - 40

        linha = f"{item['descricao']} | Qtd: {item['quantidade']} | Valor: {item['valor']}"
        c.drawString(40, y, linha[:110])
        y -= 12

    c.save()