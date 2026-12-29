from pathlib import Path
from sentence_transformers import SentenceTransformer, util
import torch
import os

os.environ['HF_HUB_OFFLINE'] = "1"

def semantic_search_retriever(corpus: list, metadata: list, query: str, top_k: int):

    model = SentenceTransformer("all-miniLM-L6-v2", local_files_only=True)
    embedded_corpus = model.encode(
        corpus,
        convert_to_tensor=True,
        show_progress_bar=True,
        batch_size=32
    )
    embedded_query = model.encode(
        query,
        convert_to_tensor=True
    )
    scores = util.cos_sim(embedded_query, embedded_corpus)
    top_scores, top_indices = torch.topk(
        scores.squeeze(0),
        k=min(top_k, len(corpus))
    )
    retriever_results = []

    for rank, (score, index) in enumerate(
        zip(top_scores, top_indices), start=1
    ):
        result = metadata[index.item()]
        retriever_results.append({
            'rank': rank,
            'score': round(score.item(), 4),
            'page': result['page'],
            'chunk_id': result['chunk_id'],
            'content': result['content']
        })
    return retriever_results