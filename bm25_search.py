import bm25s
from chunking import pages_chunk

def bm25_retriever(corpus: list, query: str):
    BM25S_RETRIEVER = bm25s.BM25(corpus=corpus)
    tokenized_data = bm25s.tokenize(corpus)
    tokenized_query = bm25s.tokenize(query)
    BM25S_RETRIEVER.index(corpus=corpus)
    results, scores = BM25S_RETRIEVER.retrieve(tokenized_query, k=3)
    return results

data = dict(enumerate(pages_chunk))
corpus = [x for x in data]


query = "How many players will play in a team?"
results = bm25_retriever(corpus, query)

print(results)