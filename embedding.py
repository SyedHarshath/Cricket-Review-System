from sentence_transformers import SentenceTransformer
import os
import torch

os.environ['HF_HUB_OFFLINE'] = "1"
model = SentenceTransformer("all-MiniLM-L6-v2")

def embedding_corpus(corpus: list) -> torch.Tensor:
    embedded_corpus = model.encode(
        corpus,
        convert_to_tensor=True,
        show_progress_bar=True,
        batch_size=32
    )
    return embedded_corpus.tolist()

def embedding_query(query: str):
    embedded_query = model.encode(
        query,
        # convert_to_tensor=True,
        show_progress_bar=True,
        batch_size=32
    )
    return embedded_query.tolist()
