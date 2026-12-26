import bm25s
from chunking import pages_chunk

def bm25_retriever(corpus: list, query: str):
    BM25S_RETRIEVER = bm25s.BM25(corpus=corpus)
    tokenized_data = bm25s.tokenize(corpus)
    tokenized_query = bm25s.tokenize([query])
    BM25S_RETRIEVER.index(corpus=corpus)
    results, scores = BM25S_RETRIEVER.retrieve(tokenized_query, k=3)
    return results,scores

corpus = [chunk for page in pages_chunk for chunk in page]


query = "How many umpires will be appointed for a Cricket match?"
results, scores = bm25_retriever(corpus, query)

# for i in corpus:
#     print(i)
#     print("\n\n")

print(results, scores)