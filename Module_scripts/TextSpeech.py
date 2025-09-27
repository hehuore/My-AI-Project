import pyttsx3
import time

class TextSpeech:
    def __init__(self, rate=150, volume=1.0):
        self.rate = rate
        self.volume = volume

    def say(self, context, pause=1):
        """
        写这么多只是为了解决pyttsx3在Windows系统里面吞句子的bug,如果使用Linux bash调试可以直接在init中初始化engine且无需释放引擎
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
        self.say("欢迎来到夜之城！", pause=0.5)
        self.say("我是你们的铁哥们儿Stan！", pause=0.5)