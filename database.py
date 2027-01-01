import chromadb
from pathlib import Path
from corpus import corpus_metadata
import embedding

def collection_creation(path: Path, name: str) -> chromadb.Collection:
    client = chromadb.PersistentClient(path=path)
    collection = client.get_or_create_collection(name=name, embedding_function=None)
    return collection

def adding_data(collection: chromadb.Collection, corpus: list, metadata: dict):
    for idx, data in enumerate(metadata):
        collection.add(
            ids=[f"id{idx}"],
            documents=[data['content']],
            embeddings=[corpus[idx]],
            metadatas=[{'title': data['title'], 'chunk': data['chunk_id']}]
    )
    return collection

def adding_data_to_database(dataset_path: Path):
    dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")

    corpus, metadata = corpus_metadata(dataset_path=dataset_path)

    embedded_corpus = embedding.embedding_corpus(corpus=corpus)
    collection = collection_creation(Path("vector_database"), name="MCC-Laws")
    collection = adding_data(collection, embedded_corpus, metadata)