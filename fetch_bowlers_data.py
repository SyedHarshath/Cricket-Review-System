from fetch_data import get_data
from dotenv import load_dotenv
import os

load_dotenv()

url = os.getenv("BOWLERS_URL")
bowlers = get_data(url=url)

bowlers.to_csv("smat-2026-stats/bowlers_stats_smat2026.csv")