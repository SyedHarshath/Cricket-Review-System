import pandas as pd
from pathlib import Path
from sqlalchemy import text
from config.database import engine

dataset_path = Path("IPL-stats-2024-2026/Bowling/Conditions")

tables = ['bowlers_deciders', 'bowlers_flat_pitches', 'bowlers_slow_pitches', 'bowlers_tight_phases']

tables_dict = {
    name: pd.read_csv(file)
    for name,file in zip(tables,dataset_path.glob("*.csv"))
}
percent_col = ['dot_percent', 'boundary_percent']

for name,df in tables_dict.items():
    df = df.drop(columns=['Rank'])
    df = df.rename(
        columns={'Bowling Style': 'bowling_style', 'Dot %': 'dot_percent', '4s & 6s': 'boundary_percent', 'Runs saved': 'runs_saved'}
    )
    df.columns = df.columns.str.lower()
    for col in percent_col:
        df[col] = (df[col].astype("string").str.replace("%","",regex=False).astype(float))
    df['runs_saved'] = df['runs_saved'].astype("string").str.replace("+","",regex=False).str.replace("−","-",regex=False).astype(float)

    records = df.to_dict("records")
    
    INSERT_QUERY = text(f"""
    INSERT INTO {name}
    (player, bowling_style, team, balls, runs, econ, wkts, dot_percent, boundary_percent, runs_saved)
    VALUES
    (:player, :bowling_style, :team, :balls, :runs, :econ, :wkts, :dot_percent, :boundary_percent, :runs_saved)
    """)

    if records:
        with engine.begin() as conn:
            conn.execute(INSERT_QUERY, records)
    print("Records Inserted into Database successfully")