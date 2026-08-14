#pip install requests

import requests

api_key = ""
resp = requests.get(
    "https://ollama.com/v1/models",
    headers = {"Authorization": f"Bearer {api_key}"}
)

for model in resp.json()["data"]:
    print(model["id"])
