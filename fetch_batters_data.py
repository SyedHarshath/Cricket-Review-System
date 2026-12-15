import os
from dotenv import load_dotenv
from fetch_data import get_data

load_dotenv()

url = os.getenv("BATTERS_URL")
batters = get_data(url=url)

batters.to_csv("smat-2026-stats/batters_stats_smat_2026.csv")