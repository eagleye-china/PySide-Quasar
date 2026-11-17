import json
import os

from openai import OpenAI

# 1. 初始化客户端
client = OpenAI(
    api_key="sk-693b99cdb94d40bb966ef8180e611cb2",
    base_url="https://api.deepseek.com"
)

# 2. 定义 AI 可以使用的工具（Tool）
tools = [
    {
        "type": "function",
        "function": {
            "name": "write_code_to_file",
            "description": "将生成的代码写入到指定的项目文件中",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "文件的相对路径，例如 src/pyside_quasar/components/primitives/radio.py"
                    },
                    "code": {
                        "type": "string",
                        "description": "完整的 Python 代码内容"
                    }
                },
                "required": ["file_path", "code"]
            }
        }
    }
]


# 3. 本地执行工具的 Python 逻辑
def write_code_to_file(file_path: str, code: str):
    # 这里写死你的项目根目录，方便测试
    base_dir = r"D:\MyProjects\PyCharm\PySide6\pyside-quasar"
    full_path = os.path.join(base_dir, file_path)

    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(code)
    return f"成功写入文件: {file_path}"


# 4. 运行智能体
def run_agent(user_prompt):
    messages = [
        {"role": "system",
         "content": "你是 PySide-Quasar 框架的 AI 架构师。请使用工具将代码直接写入本地。代码必须使用 QPainter 纯自绘，严禁 QSS。"},
        {"role": "user", "content": user_prompt}
    ]

    print(f"👤 用户: {user_prompt}\n")

    while True:
        # 请求大模型
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        message = response.choices[0].message

        # 如果没有工具调用，说明 AI 思考结束，输出结果
        if not message.tool_calls:
            print(f"🤖 AI: {message.content}")
            break

        # 如果 AI 决定调用工具
        messages.append(message)
        for tool_call in message.tool_calls:
            if tool_call.function.name == "write_code_to_file":
                args = json.loads(tool_call.function.arguments)
                print(f"🛠️ 触发行动: AI 正在调用工具写入文件 -> {args['file_path']} ...")

                # 执行本地写入操作
                result = write_code_to_file(args["file_path"], args["code"])
                print(f"✅ 执行结果: {result}\n")

                # 把结果告诉 AI，让它继续（比如让它检查有没有语法错误）
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })


if __name__ == "__main__":
    run_agent(
        "帮我写一个简单的 QPainter 绘制的 Radio 单选框组件，路径设为 src/pyside_quasar/components/primitives/radio.py")
