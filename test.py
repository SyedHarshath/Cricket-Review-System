from pathlib import Path
import re
from pypdf import PdfReader

pattern = re.compile(r"^\d+\.\d+\s+")
chunks = []
dataset_path = Path("MCC-Laws/sample.pdf")

reader = PdfReader(dataset_path)

law = ""
laws = []


for page_number, page in enumerate(reader.pages):
    text = page.extract_text()
    if text:
        for line in text.splitlines():
            print(line)
            print("----------")
            result = pattern.search(line)
            if result is not None:
                # print(f"Match:{result.group()}")
                law_number = result.group()
                law += line
                
    
print()