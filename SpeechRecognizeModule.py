#语音识别模块
#SpeechRecognition模组音频文件格式要求
# WAV: 必须是 PCM/LPCM 格式
# AIFF
# AIFF-C
# FLAC: 必须是初始 FLAC 格式；OGG-FLAC 格式不可用
import speech_recognition as sr

class SRModule:

    def __init__(self):
        print('Speech Recognition Module successfully initiated')

    # 麦克风的特定于硬件的索引获取
    def microphone_list(self):
        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            print("Microphone with name \"{1}\" found for `Microphone(device_index={0})`".format(index, name))
