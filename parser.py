import xml.etree.ElementTree as ET

def clean(tag):
    return tag.split("}", 1)[1] if "}" in tag else tag

def get_text(root, path, ns):
    el = root.find(path, ns)
    return el.text.strip() if el is not None and el.text else ""

def parse_xml(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    ns = {'nfe': root.tag.split('}')[0].strip("{")}
    
    data = {
        "emitente":{
            "nome": get_text(root, ".//nfe:emit/nfe:xNome", ns),
            "cnpj": get_text(root, ".//nfe:emit/nfe:CNPJ", ns)
        },
        "destinatario":{
            "nome": get_text(root, ".//nfe:dest/nfe:xNome", ns),
            "cnpj": get_text(root, ".//nfe:dest/nfe:CNPJ", ns)
        },
        "itens" : []
    }

    for det in root.findall(".//nfe:det", ns):
        prod = det.find("nfe:prod", ns)
        data["itens"].append({
            "descricao": get_text(prod, "nfe:xProd", ns),
            "quantidade": get_text(prod, "nfe:qCom", ns),
            "valor" : get_text(prod, "nfe:vProd", ns)
        })

    return data