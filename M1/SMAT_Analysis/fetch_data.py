import pandas as pd
import requests

def get_data(url):
    response = requests.get(url)
    data = pd.read_html(response.text)
    return data[0]