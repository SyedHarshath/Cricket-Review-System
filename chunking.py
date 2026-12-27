from pathlib import Path
from read_data import read_pdf_data

# dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

dataset_path = Path("MCC-Laws/sample.pdf")

pages = read_pdf_data(dataset_path=dataset_path)

def fixed_size_chunking(text: str, chunk_size: int):
    chunks = []
    text_words = text.split()

    for i in range(0, len(text_words), chunk_size):
        chunk_words = text_words[i: i+chunk_size]
        chunk = " ".join(chunk_words)
        chunks.append(chunk)

    return chunks

def fixed_size_chunking_with_overlap(text: str, chunk_size: int, overlap_fraction: float):
    text_words = text.split()
    chunks = []
    overlap_int = int(chunk_size*overlap_fraction)
    for i in range(0, len(text_words), chunk_size):
        chunk_words = text_words[max(i-overlap_int, 0): i+chunk_size]
        chunk = " ".join(chunk_words)
        chunks.append(chunk)

    return chunks
        
def chunking_of_pages(pages):
    pages_chunk = []
    for i in range(len(pages)):
        pages_chunk.append(fixed_size_chunking_with_overlap(pages[i], 50, 0.2))
    return pages_chunk
# print(pages_chunk)