# -*- coding: utf-8 -*-
"""
hello3.py —— 第 1 周 D5—D6 的成品（hello2.py 的升级版）

相比 hello2.py，只改了 4 件事：
  1. Key 从 .env 读，不再写死在代码里          （D6 安全）
  2. 回答改成流式输出，有打字机效果             （D5 体验）
  3. 加了 try/except，网络断了程序不会整个崩掉   （工程思维）
  4. 加了 /clear 和 /exit 两个命令              （可用性）

运行前做两件事：
  1) 终端执行：pip install openai python-dotenv
  2) 在本文件同目录建一个 .env 文件，内容一行：
         DEEPSEEK_API_KEY=sk-你的新key
"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()                                   # 读取同目录的 .env

API_KEY = os.environ.get("DEEPSEEK_API_KEY")
if not API_KEY:
    print("没找到 API Key。请在 .env 文件里写一行：")
    print("    DEEPSEEK_API_KEY=sk-你的key")
    sys.exit(1)

client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")

messages = [
    {"role": "system", "content": "你是一个简洁的中文助手，每次回答不超过两句话。"},
]

print("已启动。输入 /clear 清空对话，输入 /exit 退出。")

while True:
    # ---------- 1. 拿用户输入 ----------
    try:
        user_input = input("\n你: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\n再见。")
        break

    if not user_input:
        continue                                # 空回车，忽略
    if user_input in ("/exit", "退出"):
        print("再见。")
        break
    if user_input == "/clear":
        messages = [messages[0]]                # 只保留 system，清空历史
        print("（对话已清空）")
        continue

    messages.append({"role": "user", "content": user_input})

    # ---------- 2. 请求 + 流式接收 ----------
    print("AI: ", end="", flush=True)

    answer = ""
    try:
        stream = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            stream=True,
        )
        for chunk in stream:
            piece = chunk.choices[0].delta.content
            if piece:
                print(piece, end="", flush=True)
                answer += piece                 # 边打印边拼，才能存进历史
    except Exception as e:
        print(f"\n[出错了] {type(e).__name__}: {e}")
        print("[提示] 网络类错误直接重试；401 检查 .env 里的 key；402 检查余额。")
        messages.pop()                          # 撤回这次没答成的提问
        continue

    # ---------- 3. 存历史 ----------
    print()
    messages.append({"role": "assistant", "content": answer})
