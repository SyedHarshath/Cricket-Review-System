from pathlib import Path
import requests
import json

import ollama

MODEL_NAME = "qwen2.5vl:7b"
OLLAMA_HOST = "http://localhost:11434"

client = ollama.Client(host=OLLAMA_HOST)

query = "Provide me the details of Indian fast bowlers who can bowl in Powerplay in T20"

role = "user"

def retriever(data_path):
    data = Path(data_path)
    with open(data,"r") as file:
        content = file.readlines()
    return content

def build_prompt(query, data):
    prompt = f"Answer the following query using the relevant data i have provided you \n{query} \n{data}"
    return prompt

data = retriever("cricket_data/bowlers.txt")

prompt = build_prompt(query=query, data=data)

message = [{
    'role': role,
    'content': prompt,
    'options': {'temperature':0.4}
}]

payload = {
    'model': MODEL_NAME,
    'message': message
}

response = client.chat(model=MODEL_NAME, messages=message)

print(response)