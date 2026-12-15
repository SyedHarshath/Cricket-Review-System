"""
retrieve the relevant data based on query
"""
import bm25s
from pathlib import Path

def bm25_search(query, corpus):
    bm25_retriever = bm25s.BM25(corpus=corpus)
    tokenized_data = bm25s.tokenize(corpus)
    tokenized_query = bm25s.tokenize(query)
    bm25_retriever.index(tokenized_data)
    print(bm25_retriever)
    print(tokenized_data)
    print(tokenized_query)
    relevant_data = bm25_retriever.retrieve(query_tokens=tokenized_query,k=2)
    return relevant_data


def read_data(data_path):
    with open(data_path,"r") as f:
        data = f.readlines()
    return data

query = "Provide me the details of Indian fast bowlers who can bowl in Powerplay in T20"

data_path = Path("cricket_data/bowlers.txt")

data = read_data(data_path=data_path)

retrieved = bm25_search(query,data)
print(retrieved)