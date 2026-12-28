from read_data import read_pdf_data
from pathlib import Path
from chunking import chunking_of_pages, mixed_chunking
from pprint import pprint
from sentence_transformers import SentenceTransformer, util
import torch

dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

# dataset_path = Path("MCC-Laws/sample.pdf")

model = SentenceTransformer("all-MiniLM-L6-v2")

pages = read_pdf_data(dataset_path=dataset_path)

pages_chunk = chunking_of_pages(pages=pages)

corpus = []
metadata = []

for page_index, page_chunks in enumerate(pages_chunk):
    for chunk_index, chunk in enumerate(page_chunks):
        corpus.append(chunk)
        metadata.append({
            'page': page_index+1,
            'chunk_id': chunk_index,
            'content': chunk
        })

with open("new_chunks.txt", "w") as f:
    pprint(metadata, stream=f)

embedded_corpus = model.encode(
    corpus,
    convert_to_tensor=True,
    show_progress_bar=True,
    batch_size=32
)

query = "How many umpires will be appointed for a Cricket match?"

embedded_query = model.encode(
    query,
    convert_to_tensor=True
)

scores = util.cos_sim(embedded_query, embedded_corpus)

top_k = 3

top_scores, top_indices = torch.topk(
    scores.squeeze(0),
    k=min(top_k, len(corpus))
)

for rank, (score, index) in enumerate(
    zip(top_scores, top_indices), start=1
):

    result = metadata[index.item()]

    print(f"\n{'=' * 60}")
    print(f"Rank: {rank}")
    print(f"Similarity Score: {score.item():.4f}")
    print(f"PDF Page: {result['page']}")
    print(f"Chunk ID: {result['chunk_id']}")
    print(f"\nContent:\n{result['content']}")

# print(pages_chunk)