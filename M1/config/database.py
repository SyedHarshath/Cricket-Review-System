import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

username = os.getenv("POSTGRESQL_USERNAME")
password = os.getenv("POSTGRESQL_PASSWORD")
host = os.getenv("POSTGRESQL_HOST")
database = os.getenv("POSTGRESQL_DATABASE")
port = os.getenv("POSTGRESQL_PORT")

engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")
