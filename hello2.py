from openai import OpenAI

import os
from dotenv import load_dotenv

load_dotenv()  # 读取同目录的 .env
API_KEY = os.environ["DEEPSEEK_API_KEY"]

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com",
)

messages = [
    {"role": "system", "content": "你是一个简洁的中文助手，每次回答不超过两句话。"},
]

while True:
    try:
        user_input = input("\n你: ")
        if user_input == "退出":
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            stream=True,
        )

        full_answer = ""
        for chunk in response:
            piece = chunk.choices[0].delta.content
            if piece:
                print(piece, end="", flush=True)
                full_answer += piece
    
        print()
        messages.append({"role": "assistant", "content": full_answer})
    except Exception as e:
        print(f"\n[出错了] {type(e).__name__}: {e}")
        print("[提示] 网络类错误直接重试；401 棋查 .env 里的 key；402 棋查余额。")
        if messages and messages[-1].get("role") == "user":
            messages.pop()