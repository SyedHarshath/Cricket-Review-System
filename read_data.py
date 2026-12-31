from pypdf import PdfReader
from pathlib import Path
import re

def read_pdf_data(dataset_path: Path):

    pattern = re.compile(r"^(\d+\.\d+)\s+")
    sections = {}
    current_law = None

    dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

    reader = PdfReader(dataset_path)

    for page_number, page in enumerate(reader.pages):
        text = page.extract_text()
        if not text:
            continue
        for line in text.splitlines():
                line = line.strip()
                if not line:
                    continue
                match = pattern.match(line)
                if match:
                    current_law = match.group(1)
                    sections[current_law] = line
                elif current_law is not None:
                    sections[current_law] += " " + line
    return sections