import openai
import os

# 从环境变量读取配置，避免将密钥写入代码仓库
api_key = os.environ.get("AZURE_OPENAI_API_KEY")
endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")
deployment_name = os.environ.get("AZURE_OPENAI_DEPLOYMENT", "Home35t16")

if not api_key or not endpoint:
    raise SystemExit("请先设置环境变量 AZURE_OPENAI_API_KEY 和 AZURE_OPENAI_ENDPOINT")

# 配置 OpenAI API 客户端
openai.api_type = "azure"
openai.api_key = api_key
openai.api_base = endpoint
openai.api_version = os.environ.get("AZURE_OPENAI_API_VERSION", "0613")


def chat_with_openai(prompt):
    try:
        response = openai.ChatCompletion.create(
            engine=deployment_name,
            messages=[
                {"role": "system", "content": "你是一个帮助用户的聊天机器人。"},
                {"role": "user", "content": prompt},
            ],
            max_tokens=150,
            temperature=0.7,
        )
        return response.choices[0].message["content"].strip()
    except Exception as e:
        return f"请求失败: {e}"


if __name__ == "__main__":
    while True:
        user_input = input("你: ")
        if user_input.lower() in ["退出", "q", "quit", "exit"]:
            print("聊天结束。")
            break
        response = chat_with_openai(user_input)
        print(f"机器人: {response}")
