from parser import parse_xml
from pdf_generator import generate_pdf
import os


def main():
    xml_file = input("Caminho do XML: ").strip()

    if not os.path.exists(xml_file):
        print("Arquivo não encontrado.")
        return
    
    data = parse_xml(xml_file)

    os.makedirs("output", exist_ok=True)

    base_name = os.path.splitext(os.path.basename(xml_file))[0]
    output_pdf = os.path.join("output", base_name + ".pdf")

    generate_pdf(data, output_pdf)

    print(f"PDF gerado com sucesso: {output_pdf}")

if __name__ == "__main__":
    main()