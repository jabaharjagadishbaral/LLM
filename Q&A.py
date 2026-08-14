import os
import re
import requests

API_URL = "https://ollama.com/api/chat"
MODEL = "gpt-oss:20b"

api_key = ""

if not api_key:
    raise SystemExit("Exit")

SYSTEM_PROMPT = (
    "You are a concise Python Tutor. Answer in 3-4 lines maximum"
    "No long explanetion , no repeating questions , no filter"
    "When comparing two concepts (e.g , list vs tuple), lead with the "
    
)

question = input("you : ").strip()

request_data = {
    "model" : MODEL,
    "messages" : [
        {"role": "system","content" : SYSTEM_PROMPT },
        {"role" : "user", "content" : question}
    ],
    "stream" : False,
    "options" : {
        "temperature" : 0.2,
        "num_predict" : 300
    }
}
headers={"Authorization": f"Bearer {api_key}"}
try:
    response = requests.post(API_URL,headers=headers,json=request_data,timeout=180)
    response.raise_for_status()
    result = response.json()
    content = result["message"]["content"].strip()
    content = re.sub(r"<think>.*?<think>","", content, flags=re.DOTALL).strip()

    print("Assistant:", content if content else "(empty response)")

except requests.exceptions.Timeout:
    print ("The request took too long . try again or use a smaller model.")
