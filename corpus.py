from pathlib import Path
from read_data import read_pdf_data
from chunking import chunking_of_pages

def corpus_metadata(dataset_path: Path):

    dataset_path = Path("MCC-Laws/Laws-of-Cricket-2017-Code-4th-Edition-(2026).pdf")
    pages = read_pdf_data(dataset_path=dataset_path)
    pages_chunk = chunking_of_pages(pages=pages)

    corpus = []
    metadata = []

    for page_index, page_chunks in enumerate(pages_chunk):
        for chunk_index, chunk in enumerate(page_chunks):
            corpus.append(chunk)
            metadata.append({
                'page': page_index+1,
                'chunk_id': chunk_index,
                'content': chunk
            })

    return corpus, metadata