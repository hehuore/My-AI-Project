# # See PyCharm help at https://www.jetbrains.com/help/pycharm/

import os
from Module_scripts.SpeechRecognizeModule import *
from Module_scripts.AIRequestsModule import *
from Module_scripts.TextSpeech import *
from Module_scripts.imageoutput import *
from Module_scripts.ragagent import *

EXIT_WORDS = ["再见", "拜拜", "下次见"]


def main():
    # 1. 初始化语音播报
    ts = TextSpeech()
    ts.welcome()

    # 2. 初始化语音识别
    sr = SRModule()

    """
    3. 注意！ 在系统环境变量中添加阁下用于调用大模型的url以及api-key，并命名为OPENAI_API_URL和OPENAI_API_KEY。无它，如果懒得设置，也可直接在代码中指定url和key
    。请在运行程序之前完成此工作。 
    “”“
    ”“” 
    3. Attention! Add the URL and API-key you use to call the LLM to the system 
    environment variables, and name them OPENAI_API_URL and OPENAI_API_KEY. Alternatively, if you don't want to set 
    them up, you can directly specify the URL and key in the code. Please complete this task before running the 
    program.
    """
    url = 'https://openai.qiniu.com/v1'
    key = 'sk-0e1e23c148d7605fe362185a3b65e3fd9bf6e0c7f4212ce8d49b4fa25c7909b0'
    # url = os.getenv("OPENAI_API_URL", "https://api.openai.com/v1")
    # key = os.getenv("OPENAI_API_KEY")
    # if not key:
    #     ts.say("未检测到 API Key，请在环境变量中设置 OPENAI_API_KEY。")
    #     return
    ai = AIRequest(url, key)

    # 4. 进入语音交互循环
    while True:
        user_text = sr.Whisper_srtest(timeout=5, phrase_time_limit=10)

        if not user_text:
            ts.say("抱歉，我没有听清楚，请再说一遍。")
            continue

        # 检查退出关键词
        if any(word in user_text for word in EXIT_WORDS):
            ts.say("好的，下次见！")
            break

        # 调用大模型
        reply = ai.deliverrequest(user_text)
        if not reply:
            ts.say("抱歉，我暂时没有合适的回答。")
            continue

        # 播报模型回复
        ts.say(reply)


if __name__ == "__main__":
    main()
