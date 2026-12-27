from sentence_transformers import SentenceTransformer, util
from pathlib import Path
from read_data import read_pdf_data
from chunking import chunking_of_pages
import numpy as np

# model = SentenceTransformer("all-MiniLM-L6-v2")

# dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

dataset_path = Path("MCC-Laws/sample.pdf")

pages = read_pdf_data(dataset_path=dataset_path)

pages_chunk = chunking_of_pages(pages=pages)

corpus = dict(enumerate(pages_chunk))
# embedded_corpus = model.encode(corpus, convert_to_tensor=True)

query = "How many umpires will be appointed for a Cricket match?"
# embedded_query = model.encode(query, convert_to_tensor=True)

# scores = util.cos_sim(embedded_query, embedded_corpus)

# print(scores)

print(len(corpus))