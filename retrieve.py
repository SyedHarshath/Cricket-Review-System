"""
retrieve the relevant data based on query
"""
import bm25s
from pathlib import Path
import pandas as pd

dataset_path = Path("IPL-stats-2024-2026/Venue/grounds_stats.csv")

data = pd.read_csv(dataset_path)

