import ollama
from ollama import chat

response = chat(
    model='gemma4',
    messages=[{'role': 'user','content':'幫我寫一封恭喜信'}]
)

print(response)
print(response.message.content)