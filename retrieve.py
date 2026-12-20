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

    bm25_retriever = bm25s.BM25(corpus=corpus)
    tokenized_data = bm25s.tokenize(corpus)
    tokenized_query = bm25s.tokenize(query)
    bm25_retriever.index(tokenized_data)

    retrieval_result = []

    results, scores = bm25_retriever.retrieve(tokenized_query, k=3)
    for doc in results[0]:
        retrieval_result.append(f"Document retrieved {corpus.index(doc)}: {doc}")

    return retrieval_result

corpus = read_dataframe(dataset_path=dataset_path)
query = "Which Grounds has the Par Score of greater than 200?"

retrieval_result = bm25search(query=query, corpus=corpus)

print(f"Result of BM25 Search on query: {query}:")
print(retrieval_result)