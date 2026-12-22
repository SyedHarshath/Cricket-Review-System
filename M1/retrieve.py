"""
retrieve the relevant data based on query
"""
import bm25s
from pathlib import Path
import pandas as pd

dataset_path = Path("IPL-stats-2024-2026/Venue/grounds_stats.csv")

def read_dataframe(dataset_path):

    """Reading the data and converting it into Corpus"""

    data = pd.read_csv(dataset_path)
    data = data.to_dict(orient="records")

    corpus = [f"{x['Ground']} - Par Score: {x['Par']}" for x in data]

    return corpus


def bm25search(query, corpus):
    """Implementation of BM25search for Retrieval"""

    BM25_RETRIEVER = bm25s.BM25(corpus=corpus)
    TOKENIZED_DATA = bm25s.tokenize(corpus)
    TOKENIZED_QUERY = bm25s.tokenize(query)
    BM25_RETRIEVER.index(TOKENIZED_DATA)

    retrieval_result = []

    results, scores = BM25_RETRIEVER.retrieve(TOKENIZED_QUERY, k=3)
    for doc in results[0]:
        retrieval_result.append(f"Document retrieved {corpus.index(doc)}: {doc}")

    return retrieval_result

corpus = read_dataframe(dataset_path=dataset_path)
query = "Which Grounds has the Par Score of greater than 200?"

retrieval_result = bm25search(query=query, corpus=corpus)

print(f"Result of BM25 Search on query: {query}:")
print(retrieval_result)