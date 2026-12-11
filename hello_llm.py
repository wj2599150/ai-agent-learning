# -*- coding: utf-8 -*-
# 文件名：hello_llm.py
# 作用：第 1 周第 3—5 天，调用大模型并流式打印回答
#
# 运行前先装库（在终端里执行一次）：
#     pip install openai
#
# 运行：python hello_llm.py

from openai import OpenAI

# ↓↓↓ 把下面引号里的内容换成你自己的 Key（sk- 开头的一长串）↓↓↓
API_KEY = "sk-在这里粘贴你的key"

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com",   # 用的是 DeepSeek；换别家就改这一行
)

stream = client.chat.completions.create(
    model="deepseek-chat",                  # 点哪道菜
    messages=[
        {"role": "system", "content": "你是一个耐心的编程老师，回答要短。"},
        {"role": "user", "content": "用三句话解释什么是大语言模型"},
    ],
    stream=True,                            # 流式：一个字一个字返回
)

for chunk in stream:
    piece = chunk.choices[0].delta.content
    if piece:
        print(piece, end="", flush=True)

print()   # 最后换一行，不然提示符会粘在回答后面
