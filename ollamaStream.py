import ollama
from ollama import chat

stream = chat(
    model='gemma4',
    messages=[{'role': 'user','content':'幫我寫一封恭喜信'}],
    stream=True
)

for chunk in stream:
    print(chunk.message.content, end='',flush=True)