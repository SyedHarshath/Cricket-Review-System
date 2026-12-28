from pathlib import Path
from chunking import chunking_of_pages
from corpus import corpus_metadata
from read_data import read_pdf_data
from semantic_search import semantic_search_retriever
from bm25_search import bm25_retriever

dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

corpus, metadata = corpus_metadata(dataset_path=dataset_path)
query = "How many players will play in each team?"

bm25_results, bm25_scores = bm25_retriever(corpus=corpus, query=query)
semantic_search_results = semantic_search_retriever(corpus=corpus, metadata=metadata, query=query, top_k=3)

def reciprocal_rank_fusion(bm25_results: list, semantic_search_results: list, top_k: int, K: int):
    rrf_scores = {}
    for lst in [bm25_results, semantic_search_results]:
        for rank, item in enumerate(lst, start=1):
            if item not in rrf_scores:
                rrf_scores[item] = 0
            rrf_scores[item] += 1/(K+rank)
    sorted_items = sorted(rrf_scores, key=rrf_scores.get, reverse=True)
    top_k_indices = [int(x) for x in sorted_items[:top_k]]

    return top_k_indices

semantic_chunks_index = [result.get('chunk_id') for result in semantic_search_results]
# print(semantic_chunks_index)

## Flatten the bm25 results
bm25_chunks_index = [int(x) for result in bm25_results for x in result]