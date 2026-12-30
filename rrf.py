def reciprocal_rank_fusion(bm25_results: list, semantic_search_results: list, top_k: int, K: int):
    rrf_scores = {}
    for lst in [bm25_results, semantic_search_results]:
        for rank, item in enumerate(lst, start=1):
            if item not in rrf_scores:
                rrf_scores[item] = 0
            rrf_scores[item] += 1/(K+rank)
    sorted_items = sorted(rrf_scores, key=rrf_scores.get, reverse=True)
    top_k_indices = [int(x) for x in sorted_items[:top_k] if x is not None]

    return top_k_indices