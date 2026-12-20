import os
from sample_data import data_objects, metadata
from dotenv import load_dotenv
import chromadb
from pathlib import Path

load_dotenv()

client = chromadb.PersistentClient(
    path=Path('Vector_Database/crs_vector_db')
)

venues = client.get_or_create_collection(
    name="Venues"
)

print("ChromaDB Initialized")

venues.add(
    ids=['id1','id2','id3'],
    documents=[str(data_objects[0]),str(data_objects[1]),str(data_objects[2])],
    metadatas=[metadata[0], metadata[1], metadata[2]]
)


print("Venues data added to the ChromaDB successfully.")