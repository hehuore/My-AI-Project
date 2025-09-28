# classifier.py
# 对话分类器
from typing import Literal
import requests
import os
from functools import lru_cache

class DialogueClassifier:
    def __init__(self, url: str = "https://api.openai.com/v1", api_key: str = None, model: str = "gpt-3.5-turbo"):
        self.url = url
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        if not self.api_key:
            raise ValueError("❌ 缺少 API Key")

    @lru_cache(maxsize=128)
    def classify(self, text: str) -> Literal["image", "rag", "normal"]:
        """
        分类用户输入，返回 "image" / "rag" / "normal"
        使用 LRU 缓存，避免重复调用 API。
        """
        headers = {"Authorization": f"Bearer {self.api_key}"}
        prompt = f"""
        你是一个分类器，负责判断用户请求类型。只输出一个词：
        - 如果用户想要生成或绘制图片，输出 "image"
        - 如果用户在询问文档、论文、资料、知识库相关内容，输出 "rag"
        - 其他情况（闲聊、普通提问），输出 "normal"

        用户输入：{text}
        """

        payload = {
            "model": self.model,
            "messages": [{"role": "system", "content": prompt}]
        }

        try:
            resp = requests.post(self.url + "/chat/completions", json=payload, headers=headers, timeout=30)
            resp.raise_for_status()
            result = resp.json()["choices"][0]["message"]["content"].strip().lower()
            if "image" in result:
                return "image"
            elif "rag" in result:
                return "rag"
            else:
                return "normal"
        except Exception as e:
            print(f"⚠️ 分类失败: {e}")
            return "normal"
