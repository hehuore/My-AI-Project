# This is a sample Python script.
# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
# # See PyCharm help at https://www.jetbrains.com/help/pycharm/

from Module_scripts.SpeechRecognizeModule import *
from Module_scripts.AIRequestsModule import *
from Module_scripts.TextSpeech import *

ts=TextSpeech()
ts.welcome()
sr=SRModule()
question=sr.Whisper_srtest()

"""
注意！
在下面输入阁下用于调用大模型的url以及api-key，请在运行程序之前完成此工作。

Attention!
Please enter the URL and API-key you will use to call the LLM below, and complete this task before running the program.
"""
url='https://openai.qiniu.com/v1'
key='sk-0e1e23c148d7605fe362185a3b65e3fd9bf6e0c7f4212ce8d49b4fa25c7909b0'
ai=AIRequest(url,key)
feedback=ai.deliverrequest(question)

ts.say(feedback)