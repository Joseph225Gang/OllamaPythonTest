import requests
from PIL import Image
import matplotlib.pyplot as plt
import ollama
from ollama import chat

with open("C:/Ollama Python/turtle.jpg", "rb") as f:
    img1 = f.read()

with open("C:/Ollama Python/turtle1.jpg", "rb") as f:
    img2 = f.read()

response = chat(
    model='gemma4',
    messages=[{'role':'user','content':'請比較這兩張圖片的差異','images':[img1, img2]}]
)

print(response.message.content)


