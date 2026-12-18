import pandas as pd
from pathlib import Path
from sqlalchemy import text
from config.database import engine

dataset_path = Path("IPL-stats-2024-2026/Venue/grounds_stats.csv")

table = "venue"

df = pd.read_csv(dataset_path)

df = df.rename(
    columns={'Chasing wins':'chasing_wins','Toss winner wins': 'toss_winner_wins' ,'Spin overs': 'spin_overs','In a word': 'in_a_word', 'Par': 'par_score'}
)

percent_cols = ['chasing_wins', 'toss_winner_wins', 'spin_overs']

for col in percent_cols:
    df[col] = (df[col].str.replace("%","",regex=False).astype(float))

df.columns = df.columns.str.lower()

records = df.to_dict("records")

INSERT_QUERY = text(f"""
    INSERT INTO {table}
    (ground, city, competition, matches, par_score, chasing_wins, toss_winner_wins, spin_overs, in_a_word)
    VALUES
    (:ground, :city, :competition, :matches, :par_score, :chasing_wins, :toss_winner_wins, :spin_overs, :in_a_word)
    """)

with engine.begin() as conn:
    conn.execute(INSERT_QUERY, records)

print(f"Records inserted into the {table} Successfully")