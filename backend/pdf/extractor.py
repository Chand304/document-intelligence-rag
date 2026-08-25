import fitz

from backend.text.cleaner import clean_text
def extract_text_from_pdf(pdf_file):
    document = fitz.open(stream=pdf_file.read(), filetype="pdf")

    pages = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text()

        text = clean_text(text)

        pages.append({
            "page_number": page_number,
            "text": text
        })

    document.close()

    return pages