import bm25s

def bm25_retriever(corpus: list, query: str):
    BM25S_RETRIEVER = bm25s.BM25(corpus=corpus)
    tokenized_data = bm25s.tokenize(corpus)
    tokenized_query = bm25s.tokenize([query])
    BM25S_RETRIEVER.index(corpus=corpus)
    results, scores = BM25S_RETRIEVER.retrieve(tokenized_query, k=3)
    return results,scores