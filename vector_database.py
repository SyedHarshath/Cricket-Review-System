import weaviate
from weaviate.classes.config import Configure
import os
from sample_data import data_objects
from dotenv import load_dotenv

load_dotenv()

WEAVIATE_URL = os.getenv("WEAVIATE_URL")
WEAVIATE_API_KEY = os.getenv("WEAVIATE_API_KEY")

with weaviate.connect_to_weaviate_cloud(
    cluster_url=WEAVIATE_URL,
    auth_credentials=WEAVIATE_API_KEY,
) as client:
    venues = client.collections.create(
        name='Venue',
        vector_config=Configure.Vectors.text2vec_weaviate() # Configure Weaviate Embeddings vectorizer
    )

    venues = client.collections.use("Venue")
    venues.data.ingest(data_objects)

    print(f"Imported and vectorized {len(venues)} into the Weaviate Vector Database")