# AIRequestsModule.py
# AI调用模块

from openai import OpenAI


class AIRequest:

    def __init__(self, base_url, api_key, model_name):
        self.openai_base_url = base_url
        self.openai_api_key = api_key
        self.client = OpenAI(
            base_url=self.openai_base_url,
            api_key=self.openai_api_key
        )
        self.messages = []
        self.model_name = model_name

    # 获取可用模型列表
    def modelslist(self):
        models = self.client.models.list()
        for model in models.data:
            print(f"模型ID: {model.id}")

    # 发送请求
    def deliverrequest(self, content):
        self.messages.append({'role': 'user', 'content': content})
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=self.messages,
            stream=True,  # 流式输出开关
            max_tokens=1024
        )

        # 逐步接收并处理响应
        feedback = ""
        for chunk in response:
            if chunk.choices[0].delta.content:
                feedback += chunk.choices[0].delta.content

        self.messages.append({"role": "assistant", "content": feedback})
        print("回复:")
        print(feedback)
        return feedback
