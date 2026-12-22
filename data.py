from pypdf import PdfReader
from pathlib import Path

dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

reader = PdfReader(dataset_path)

page = reader.pages[0]

print(page.extract_text())