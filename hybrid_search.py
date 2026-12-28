from pathlib import Path
from chunking import chunking_of_pages
from corpus import corpus_metadata
from read_data import read_pdf_data
from semantic_search import semantic_search_retriever
from bm25_search import bm25_retriever

dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

corpus, metadata = corpus_metadata(dataset_path=dataset_path)
query = ""

bm25_results, bm25_scores = bm25_retriever(corpus=corpus, query=query)
semantic_search_results = semantic_search_retriever()