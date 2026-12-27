from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

corpus = ["Deep learning for NLP is powerful.", "Python is a programming language."]
corpus = model.encode(corpus, convert_to_tensor=True)

query = "What is Python?"
query = model.encode(query, convert_to_tensor=True)

scores = util.cos_sim(query, corpus)

print(scores)
