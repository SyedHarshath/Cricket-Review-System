from pathlib import Path
import re
from pypdf import PdfReader

pattern = re.compile(r"^\d+\.\d+\s+")
chunks = []
dataset_path = Path("MCC-Laws/sample.pdf")

reader = PdfReader(dataset_path)

pages = ""

for i in range(len(reader.pages)):
    pages += reader.pages[i].extract_text()

result = pattern.search("2.1 Appointment and attendance")

print(result.group() if result is not None else "No match")