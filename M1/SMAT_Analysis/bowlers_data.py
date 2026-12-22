import json
from pathlib import Path
from collections import defaultdict

dataset_path = Path("smat-2026")

bowlers = defaultdict(int)

for file in dataset_path.glob("*.json"):
    with open(file,"r") as f:
        content = json.load(f)
    for inning in range(len(content['innings'])):
        for over in range(len(content['innings'][inning]['overs'])):
            for delivery in range(len(content['innings'][inning]['overs'][over]['deliveries'])):
                if 'wickets' in content['innings'][inning]['overs'][over]['deliveries'][delivery]:
                    if content['innings'][inning]['overs'][over]['deliveries'][delivery]['wickets'][0]['kind'] != 'run out':
                        bowler = content['innings'][inning]['overs'][over]['deliveries'][delivery]['bowler']
                        if bowler not in bowlers:
                            bowlers[bowler] = 1
                        else:
                            bowlers[bowler] += 1
            
top_bowlers = sorted(bowlers.items(),key=lambda item:item[1], reverse=True)
print(top_bowlers)

with open("top_wicket_takers.json","w") as f:
    json.dump(top_bowlers,f)