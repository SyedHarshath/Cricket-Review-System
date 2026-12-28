from sentence_transformers import SentenceTransformer, util
from pathlib import Path
from read_data import read_pdf_data
from chunking import chunking_of_pages
import numpy as np
import torch
from pprint import pprint

model = SentenceTransformer("all-MiniLM-L6-v2")

dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

# dataset_path = Path("MCC-Laws/sample.pdf")

pages = read_pdf_data(dataset_path=dataset_path)

pages_chunk = chunking_of_pages(pages=pages)

query = "How many umpires will be appointed for a Cricket match?"
embedded_query = model.encode(query, convert_to_tensor=True)

corpus = [corpus for corpora in pages_chunk for corpus in corpora]

embedded_corpus = [model.encode(corpus,convert_to_tensor=True) for corpora in pages_chunk for corpus in corpora]

scores = util.cos_sim(embedded_query, embedded_corpus)

scores = scores.tolist()

scores = [x for score in scores for x in score]
scores_dict = {ind: scores[ind] for ind in range(len(scores))}

sorted_scores = dict(sorted(scores_dict.items(), key=lambda x:x[1], reverse=True))

top_3 = dict(list(sorted_scores.items())[:3])

results = [corpus[chunk_index] for chunk_index in range(len(corpus)) if chunk_index in top_3.keys()]

print(results)