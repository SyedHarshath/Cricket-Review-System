import re
from read_data import read_pdf_data
from pathlib import Path
from pprint import pprint

def fixed_size_chunking(text: str, chunk_size: int) -> list:
    chunks = []
    text_words = text.split()
    for i in range(0, len(text_words), chunk_size):
        chunk_words = text_words[i: i+chunk_size]
        chunk = " ".join(chunk_words)
        chunks.append(chunk)
    return chunks

def fixed_size_chunking_with_overlap(text: str, chunk_size: int, overlap_fraction: float) -> list:
    text_words = text.split()
    chunks = []
    overlap_int = int(chunk_size*overlap_fraction)
    for i in range(0, len(text_words), chunk_size):
        chunk_words = text_words[max(i-overlap_int, 0): i+chunk_size]
        chunk = " ".join(chunk_words)
        chunks.append(chunk)
    return chunks

def mixed_chunking(text: str) -> list:
    chunks = text.split("\n==")
    new_chunks = []
    chunk_buffer = ""
    min_length = 50
    for chunk in chunks:
        new_buffer = chunk_buffer + chunk
        new_buffer_words = new_buffer.split(" ")
        if len(new_buffer_words) < min_length:
            chunk_buffer = new_buffer
        else:
            new_chunks.append(new_buffer)
            chunk_buffer = ""
    if len(chunk_buffer) > 0:
        new_chunks.append(chunk_buffer)
    return new_chunks
        
def structure_based_chunking(dataset_path) -> dict:
    reader = read_pdf_data(dataset_path)
    law_pattern = re.compile(r"^(\d+\.\d+)\s+")
    laws = {}
    current_law = None
    title_pattern = re.compile(r"^(\d+\.\d+\.+\d)\s+")

    for page_number, page in enumerate(reader.pages):
        text = page.extract_text()
        if not text:
            continue
        for line in text.splitlines():
                line = line.replace("\xa0"," ").strip()
                if not line:
                    continue
                match = law_pattern.match(line)
                if match:
                    current_law = float(match.group(1))
                    law_title = line[match.end():].strip()
                    laws[current_law] = {
                        "title": law_title,
                        "law": line
                    }
                elif current_law is not None:
                    laws[current_law]['law'] += " " + line
    return laws

print(structure_based_chunking(Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")))