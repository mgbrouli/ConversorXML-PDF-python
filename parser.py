import xml.etree.ElementTree as ET

def clean_tag(tag):
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def parse_xml(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()


    data = []

    def walk(element, level=0):
        if level > 4:
            return
        tag = clean_tag(element.tag)
        text = element.text.strip() if element.text else ""

        if text and len(text) < 200:
            data.append((tag, text))

        
        for child in element:
            walk(child, level + 1)
        
    walk(root)
    return data