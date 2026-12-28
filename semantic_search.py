from pathlib import Path
from sentence_transformers import SentenceTransformer, util
import torch

def semantic_search_retriever(corpus: list, metadata: list, query: str, top_k: int):

    model = SentenceTransformer("all-miniLM-L6-v2")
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
    semantic_retriever_results = {}

    for rank, (score, index) in enumerate(
        zip(top_scores, top_indices), start=1
    ):
        result = metadata[index.item()]
        semantic_retriever_results['rank'] = rank
        semantic_retriever_results['score'] = round(score.item(),4)
        semantic_retriever_results['page'] = result['page']
        semantic_retriever_results['chunk_id'] = result['chunk_id']
        semantic_retriever_results['content'] = result['content']

    return semantic_retriever_results