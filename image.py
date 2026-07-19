import requests
from PIL import Image
import matplotlib.pyplot as plt
import ollama
from ollama import chat



img = Image.open("C://Ollama Python/turtle.jpg")
response = chat(
    model='gemma4',
    messages=[{'role':'user','content':'請描述這張圖片','images':["C://Ollama Python/turtle.jpg"]}]
)

print(response.message.content)


plt.imshow(img)
plt.axis("off")
plt.show()
