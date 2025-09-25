# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# # See PyCharm help at https://www.jetbrains.com/help/pycharm/

from SpeechRecognizeModule import *
from AIRequestsModule import *
from TextSpeech import *

ts=TextSpeech()
ts.welcome()
sr=SRModule()
#sr.microphone_list()
sr.Whisper_srtest()

#此处输入用于调用大模型的url以及api-key
url='https://openai.qiniu.com/v1'
key='sk-0e1e23c148d7605fe362185a3b65e3fd9bf6e0c7f4212ce8d49b4fa25c7909b0'
ai=AIRequest(url,key)
ai.deliverrequest(sr.context)

ts.say(ai.feedback)