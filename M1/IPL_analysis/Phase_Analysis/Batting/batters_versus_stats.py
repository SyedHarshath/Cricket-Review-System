import pandas as pd
from pathlib import Path
from config.database import engine
from sqlalchemy import text

dataset_path = Path("IPL-stats-2024-2026/Batting/Versus")

tables = ['batters_vs_best_bowlers', 'batters_vs_leftarmspin', 'batters_vs_legspin', 'batters_vs_lhf', 'batters_vs_offspin', 'batters_vs_pace', 'batters_vs_rhf', 'batters_vs_spin']

tables_dict = {
    name: pd.read_csv(file)
    for name,file in zip(tables,dataset_path.glob("*.csv"))
}

percent_cols = ['dot_percent', 'boundary_percent']

for name,df in tables_dict.items():
    df = df.drop(columns=['Rank'])
    df.rename(
        columns={'Dot %': 'dot_percent','4s & 6s': 'boundary_percent', 'Runs vs avg': 'runs_vs_avg'},
        inplace=True
    )

    df.columns = df.columns.str.lower()

    for col in percent_cols:
        df[col] = (df[col].str.replace("%","",regex=False).astype(float))

    df['runs_vs_avg'] = df['runs_vs_avg'].astype("string").str.replace("−","-",regex=False).str.replace("+","",regex=False).astype(float)

    records = df.to_dict("records")

    INSERT_QUERY = text(f"""
    INSERT INTO {name} 
    (player, team, balls, runs, sr, outs, dot_percent, boundary_percent, runs_vs_avg)
    VALUES
    (:player, :team, :balls, :runs, :sr, :outs, :dot_percent, :boundary_percent, :runs_vs_avg)
""")

    if records:
        with engine.begin() as conn:
            conn.execute(INSERT_QUERY, records)

    print("Records inserted into the Database successfully")