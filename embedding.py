from sentence_transformers import SentenceTransformer
import os
import torch

os.environ['HF_HUB_OFFLINE'] = "1"

def embedding_corpus(corpus: list) -> torch.Tensor:
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embedded_corpus = model.encode(
        corpus,
        convert_to_tensor=True,
        show_progress_bar=True,
        batch_size=32
    )
    return embedded_corpus