import requests
from pprint import pprint


URL = "http://localhost:11434/api/chat"

payload = {
    "model": "gemma4",
    "messages": [
        {"role":"system","content":"請以**英文**回答使用者問題"},
        {"role":"user","content":"請列出人口最多的 **** 個國家，使用 name 和 population 這兩個欄位，並以 JSON 格式回復"}
    ],
    "format": "json",
    "stream": False
}

response = requests.post(URL, json=payload)

result = response.json()
pprint(result)