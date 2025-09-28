# main.py
import os
from Module_scripts.SpeechRecognizeModule import SRModule
from Module_scripts.AIRequestsModule import AIRequest
from Module_scripts.TextSpeech import TextSpeech
from Module_scripts.imageoutput import generate_image_via_api
from Module_scripts.ragagent import RAGAgent
from Module_scripts.classifier import DialogueClassifier
from Module_scripts.logger import Logger

EXIT_WORDS = ["再见", "拜拜", "下次见", "bye", "再見"]


def main():
    # 初始化日志
    logger = Logger()

    # 初始化 TTS
    ts = TextSpeech()
    ts.welcome()

    # 初始化语音识别
    sr = SRModule()

    """
        注意！ 
        在系统环境变量中添加阁下用于调用大模型的url以及api-key，并命名为OPENAI_API_URL和OPENAI_API_KEY。
        无它，如果懒得设置，也可直接在代码中指定url和key
        。请在运行程序之前完成此工作。 
    “”“
    ”“” 
        Attention! 
        Add the URL and API-key you use to call the LLM to the system 
        environment variables, and name them OPENAI_API_URL and OPENAI_API_KEY. Alternatively, if you don't want to set 
        them up, you can directly specify the URL and key in the code. Please complete this task before running the 
        program.
    """
    url = 'https://openai.qiniu.com/v1'
    key = 'sk-0e1e23c148d7605fe362185a3b65e3fd9bf6e0c7f4212ce8d49b4fa25c7909b0'
    # url = os.getenv("OPENAI_API_URL")
    # key = os.getenv("OPENAI_API_KEY")
    # if not key:
    #     ts.say("未检测到 API Key，请在环境变量中设置 OPENAI API KEY。")
    #     return

    # 初始化 AI / RAG / 分类器
    ai = AIRequest(url, key)
    rag_agent = RAGAgent(persist_directory="chroma_db", openai_api_key=key)
    classifier = DialogueClassifier(url, key)

    logger.info("系统已启动，等待用户语音输入...")

    # === 主循环 ===
    while True:
        user_text = sr.Whisper_srtest(timeout=5, phrase_time_limit=10)

        if not user_text:
            ts.say("抱歉，我没有听清楚，请再说一遍。")
            logger.warning("未识别到有效语音")
            continue

        logger.info(f"用户语音识别结果: {user_text}")

        # 检查退出
        if any(word in user_text for word in EXIT_WORDS):
            ts.say("好的，下次见！")
            logger.info("检测到退出指令，系统结束运行。")
            break

        # === 对话分类 ===
        category = classifier.classify(user_text)
        logger.info(f"分类结果: {category}")

        if category == "image":
            ts.say("好的，正在生成图片。")
            path = generate_image_via_api(user_text, out_path="output.png", api_key=key)
            if path:
                ts.say("图片已生成，保存为 output.png")
                logger.info(f"图片生成成功: {path}")
            else:
                ts.say("抱歉，图片生成失败。")
                logger.error("图片生成失败")

        elif category == "rag":
            reply = rag_agent.answer(user_text)
            ts.say(reply)
            logger.info(f"RAG 回答: {reply}")

        else:  # 普通对话
            reply = ai.deliverrequest(user_text)
            ts.say(reply)
            logger.info(f"AI 回答: {reply}")


if __name__ == "__main__":
    main()
