from pathlib import Path
from read_data import read_pdf_data
from chunking import structure_based_chunking

def corpus_metadata(dataset_path: Path):
    reader = read_pdf_data(dataset_path=dataset_path)
    laws = structure_based_chunking(reader=reader)
    corpus = []
    metadata = []
    for law, laws_chunks in laws.items():
            corpus.append(laws_chunks['law'])
            metadata.append({
                'law': law,
                'title': laws_chunks['title'],
                'chunk_id': laws_chunks['chunk_id'],
                'content': laws_chunks['law']
            })
    return corpus, metadata