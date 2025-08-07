import fitz

def parse_pdf_to_paragraphs(pdf_path):
    doc = fitz.open(pdf_path)
    paragraphs = []
    for page in doc:
        text = page.get_text()
        for i, para in enumerate(text.split("\n\n")):
            if len(para.strip()) > 50:
                paragraphs.append({"id": f"p{i}", "text": para.strip()})
    return paragraphs
