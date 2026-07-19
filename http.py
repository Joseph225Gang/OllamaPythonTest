import requests
from pprint import pprint

URL = "http://localhost:11434/api/chat"

payload = {
    "model": "gemma4",
    "messages": [
        {"role":"system","content":"請以**英文**回答使用者問題"},
        {"role":"user","content":"請列出人口最多的五個國家以及人口數"}
    ],
    "stream": False
}

response = requests.post(URL, json=payload)

result = response.json()
pprint(result)