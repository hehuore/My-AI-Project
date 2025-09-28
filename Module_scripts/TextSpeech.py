# TextSpeech.py
# tts语音播报模块
import pyttsx3
import time
import re

class TextSpeech:
    def __init__(self, rate=150, volume=1.0):
        self.rate = rate
        self.volume = volume

    def clean_text(text: str) -> str:
        """
        因为Whisper在进行播报时无法处理某些字符，所以在这里提供清理大模型返回的文本的方法，去掉 emoji、markdown 符号等
        只保留普通可读汉字、英文、数字和常见标点
        当然，编者在ragagent.py里也为阁下准备了langchain的清理文本方法，具体用哪种可任君选择
        """
        # 去掉 markdown 特殊符号（*、_、` 等）
        text = re.sub(r"[*_`~#>\-]", "", text)

        # 去掉 emoji 和其他不可见字符
        emoji_pattern = re.compile(
            "["
            u"\U0001F600-\U0001F64F"  # 表情
            u"\U0001F300-\U0001F5FF"  # 符号 & 图形
            u"\U0001F680-\U0001F6FF"  # 交通 & 地标
            u"\U0001F1E0-\U0001F1FF"  # 国旗
            "]+",
            flags=re.UNICODE,
        )
        text = emoji_pattern.sub(r'', text)

        # 去掉多余空格
        text = re.sub(r"\s+", " ", text).strip()

        return text

    def say(self, context, pause=1):
        """
        写这么多只是为了解决pyttsx3在Windows系统里面吞句子的bug
        如果使用Linux bash调试,可以直接在init中初始化engine且无需释放引擎
        """
        print(f"正在播放: {context}")
        engine = pyttsx3.init()
        engine.setProperty('rate', self.rate)
        engine.setProperty('volume', self.volume)
        engine.say(context)
        engine.runAndWait()
        engine.stop()   # 释放引擎
        if pause > 0:
            time.sleep(pause)

    def welcome(self):
        self.say("欢迎使用内置AI智能语音助手，有什么问题都可以向我询问！", pause=0.5)