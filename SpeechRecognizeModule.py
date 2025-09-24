# 语音识别模块
# SpeechRecognition模组音频文件格式要求
# WAV: 必须是 PCM/LPCM 格式
# AIFF
# AIFF-C
# FLAC: 必须是初始 FLAC 格式；OGG-FLAC 格式不可用
import speech_recognition as sr
import webbrowser as wb

class SRModule:

    def __init__(self):
        print('Speech Recognition Module successfully initiated')

    # 麦克风的特定于硬件的索引获取
    def microphone_list(self):
        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            print("Microphone with name \"{1}\" found for `Microphone(device_index={0})`".format(index, name))

    def google_srtest(self):
        # 你的谷歌浏览器.exe地址
        chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe %s'
        r = sr.Recognizer()

        with sr.Microphone() as source:
            print('Say Something!')
            audio = r.listen(source)
            print('Done!')

        try:
            text = r.recognize_google(audio)
            print('Google thinks you said:\n' + text)
            lang = 'en'

            # speak.tts(text, lang)

            f_text = 'https://www.google.co.in/search?q=' + text
            wb.get(chrome_path).open(f_text)

        except Exception as e:
            print(e)

    def Whisper_srtest(self):
        r = sr.Recognizer()
        print('Speaking,please!')
        with sr.Microphone() as source:
            audio = r.listen(source, timeout=3, phrase_time_limit=5)

        # recognize speech using whisper
        try:
            print("Whisper thinks you said: " + r.recognize_whisper(audio, language="english"))
        except sr.UnknownValueError:
            print("Whisper could not understand audio")
        except sr.RequestError as e:
            print("Could not request results from Whisper")
