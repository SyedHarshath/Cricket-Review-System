import pandas as pd
from pathlib import Path
from sqlalchemy import text
from config.database import engine

dataset_path = Path("IPL-stats-2024-2026/Batting/Conditions")

percent_cols = ['dot_percent', 'boundary_percent']

tables = ['batters_deciders','batters_flat_pitches','batters_slow_pitches','batters_tight_phases']

tables_dict = {
    name: pd.read_csv(file)
    for name,file in zip(tables,dataset_path.glob("*.csv"))
}

for name,df in tables_dict.items():
    df.rename(
        columns={'Dot %': 'dot_percent', '4s & 6s': 'boundary_percent', 'Runs vs avg': 'runs_vs_avg'},
        inplace=True
    )
    df = df.drop(columns=['Rank'])
    for col in percent_cols:
        df[col] = (df[col].str.replace("%","",regex=False).astype(float))

    df['runs_vs_avg'] = df['runs_vs_avg'].astype("string").str.replace("+","",regex=False).str.replace("−","-",regex=False).astype(float)
    df.columns = df.columns.str.lower()

    INSERT_QUERY = text(f"""
    INSERT INTO {name}
    (player, team, balls, runs, sr, outs, dot_percent, boundary_percent, runs_vs_avg)
    VALUES
    (:player, :team, :balls, :runs, :sr, :outs, :dot_percent, :boundary_percent, :runs_vs_avg)
    """)

    records = df.to_dict("records")

    if records:
        with engine.begin() as conn:
            conn.execute(INSERT_QUERY, records)

    print("Records inserted into the Database successfully.")
