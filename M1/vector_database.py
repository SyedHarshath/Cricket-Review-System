import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import json
import psycopg
from sqlalchemy import event, text
from config.database import engine
from pgvector.psycopg2 import register_vector

load_dotenv()

hf_token = os.getenv("HUGGING_FACE_TOKEN")

@event.listens_for(engine, "connect")
def connect(dbapi_connection, connection_record):
    print(connection_record)
    register_vector(dbapi_connection)
    
# model = SentenceTransformer("all-miniLM-L6-v2")

with engine.begin() as conn:
    rows = conn.execute(text("""
    SELECT * FROM crs_batters
""")).fetchall()
    print(rows)