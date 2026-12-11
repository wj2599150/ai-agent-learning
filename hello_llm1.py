from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.environ["DEEPSEEK_API_KEY"]

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com",
)

stream = client.chat.completions.create(
    model="deepseek-chat",
    messages= [
        {"role": "system", "content": "你是一个简洁的中文助手，每次回答不超过两句话。"}
    ],
    stream=True,                      
)

full_answer = ""                                        
for chunk in stream:
    piece = chunk.choices[0].delta.content
    if piece:
        print(piece, end="",flush=True)
        full_answer += piece

messages = [
    {"role": "system", "content": "你是一个简洁的中文助手，每次回答不超过两句话。"},
]

while True:
    user_input = input("\n你: ")
    if user_input == "退出":
        break
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
    )

    answer = response.choices[0].message.content
    print("AI: " + answer)
    messages.append({"role": "assistant", "content": answer})