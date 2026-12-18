from config.database import engine
import pandas as pd
from sqlalchemy import text

df_batting_pp = pd.read_csv("IPL-stats-2024-2026\Batting\IPL_Powerplay_Batting_stats_2024-2026.csv")
df_batting_middle = pd.read_csv("IPL-stats-2024-2026\Batting\IPL_Middle_Overs_Batting_stats_2024-2026.csv")
df_batting_death = pd.read_csv("IPL-stats-2024-2026\Batting\IPL_Death_Batting_stats_2024-2026.csv")

tables = {
    "batters_powerplay": df_batting_pp,
    "batters_middle": df_batting_middle,
    "batters_death": df_batting_death
}

percent_cols = [
    "dot_percent",
    "boundary_percent",
    "of_his_balls"
]

for table_name, df in tables.items():
    df.rename(
        columns={"Dot %": "dot_percent","4s & 6s": "boundary_percent", "Of his balls": "of_his_balls","Runs vs avg": "runs_vs_avg"},
        inplace=True
    )

    for col in percent_cols:
        df[col] = (df[col].str.replace("%","",regex=False).astype(float))

    df["runs_vs_avg"] = df["runs_vs_avg"].astype("string").str.replace("−","-",regex=False).str.replace("+","",regex=False).astype(float)

    df.columns = df.columns.str.lower()

    insert_query = text(f"""
    INSERT INTO {table_name}
    (player, team, balls, runs, sr, outs, dot_percent, boundary_percent, of_his_balls, runs_vs_avg)
    VALUES
    (:player, :team, :balls, :runs, :sr, :outs, :dot_percent, :boundary_percent, :of_his_balls, :runs_vs_avg)
""")
    records = df.to_dict("records")

    if records:
        with engine.begin() as conn:
            conn.execute(insert_query, records)

    print("Records Inserted into the database successfully.")