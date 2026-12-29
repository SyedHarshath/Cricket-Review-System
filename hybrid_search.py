from pathlib import Path
from corpus import corpus_metadata
from semantic_search import semantic_search_retriever
from bm25_search import bm25_retriever
from query_results import results_retrieval
from rrf import reciprocal_rank_fusion

def hybrid_search_results(dataset_path: Path) -> list:

    corpus, metadata = corpus_metadata(dataset_path=dataset_path)
    query = "How many players will play in each team?"

    bm25_results, bm25_scores = bm25_retriever(corpus=corpus, query=query)
    semantic_search_results = semantic_search_retriever(corpus=corpus, metadata=metadata, query=query, top_k=3)

    semantic_chunks_index = [result.get('chunk_id') for result in semantic_search_results]
    bm25_chunks_index = [int(x) for result in bm25_results for x in result]
    top_k_indices = reciprocal_rank_fusion(bm25_results=bm25_chunks_index, semantic_search_results=semantic_chunks_index, top_k=3, K=60)
    final_results = results_retrieval(corpus=corpus, indices=top_k_indices)

    return final_results