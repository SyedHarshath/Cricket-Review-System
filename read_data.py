from pypdf import PdfReader
from pathlib import Path

def read_pdf_data(dataset_path: Path):
    reader = PdfReader(dataset_path)
    pages = []

    for i in range(len(reader.pages)):
        page = reader.pages[i]
        pages.append(page.extract_text())

    return pages
