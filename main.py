from hybrid_search import hybrid_search_results
from pathlib import Path
from corpus import corpus_metadata

dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

corpus, metadata = corpus_metadata(dataset_path=dataset_path)
    
query = "How many players will play in each team?"
retrieval_results = hybrid_search_results(corpus=corpus, metadata=metadata, query=query)

print(retrieval_results)