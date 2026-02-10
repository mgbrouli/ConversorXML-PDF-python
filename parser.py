import xml.etree.ElementTree as ET

def parse_xml(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()


    data = []

    def walk(element, prefix=""):
        tag = f"{prefix}{element.tag}"
        text = element.text.strip() if element.text else ""

        if text:
            data.append((tag, text))

        
        for child in element:
            walk(child, prefix=tag + " > ")
        
    walk(root)
    return data