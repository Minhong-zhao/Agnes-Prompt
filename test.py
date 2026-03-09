import os
from openai import OpenAI
from dotenv import load_dotenv

# ====== 关键：加载 .env 文件 ======
load_dotenv()   # 默认会读取当前目录下的 .env

# ====== 配置 ======
MODEL = "google-ai-studio/gemini-2.5-flash"

# SYSTEM_PROMPT_PATH = "/mnt/data/ZMH/prompt_Agnes/prompt/v0_prompt.md"
SYSTEM_PROMPT_PATH = "/mnt/data/ZMH/prompt_Agnes/prompt/v0_prompt.md"
CONTEXT_PATH = "/mnt/data/ZMH/prompt_Agnes/test_case/test_case_03.txt"

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

system_prompt = read_file(SYSTEM_PROMPT_PATH)
context_prompt = read_file(CONTEXT_PATH)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),  # 现在能正确读到了
    base_url="https://app.onerouter.pro/v1"
)

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": context_prompt}
    ],
    temperature=0.6,
    max_tokens=2048
)

print("===== MODEL OUTPUT =====")
print(response.choices[0].message.content)
