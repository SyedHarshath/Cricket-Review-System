from pathlib import Path
import pandas as pd
import json
batters = {}
dataset_path = Path("smat-2026")
for file in dataset_path.iterdir():
    if file.is_file():
        with open(file,"r") as f:
            content = json.load(f)
            for k in range(len(content['innings'])):
                for i in range(len(content['innings'][k]['overs'])):
                    for j in range(len(content['innings'][k]['overs'][i]['deliveries'])):
                        run = content['innings'][k]['overs'][i]['deliveries'][j]['runs']['batter']
                        # runs_scored = runs_scored + run + content['innings'][k]['overs'][i]['deliveries'][j]['runs']['extras']
                        batter = content['innings'][k]['overs'][i]['deliveries'][j]['batter']
                        # print(content['innings'][1]['overs'][i]['deliveries'][j]['actual_delivery'])
                        if batter not in batters:
                            batters[batter] = run
                        else:
                            batters[batter] += run

top_batters = sorted(batters.items(),key=lambda item:item[1], reverse=True)
print(top_batters)
with open("data.json","w") as f:
    json.dump(top_batters,f)
