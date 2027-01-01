from hybrid_search import hybrid_search_results
from pathlib import Path
import chromadb
from database import collection_creation

collection = collection_creation(path=Path("vector_database"), name="MCC-Laws")

collection.peek()

result = collection.get()

corpus = result['documents']
metadata = result['metadatas']

# query = "What is the exact length of a cricket pitch between the two sets of stumps?"
query = "What happens if a bowler bowls a no-ball?"
retrieval_results = hybrid_search_results(corpus=corpus, metadata=metadata, query=query)

print(retrieval_results)