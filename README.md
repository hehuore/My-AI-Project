# 🔑程序运行说明及项目介绍

### 项目介绍

本项目设计并实现了一个基于语音交互的智能 Agent 系统，用户可通过语音与系统进行自然对话。系统核心功能包括语音识别（Whisper）、语音合成（pyttsx3）、大语言模型对话（LLM）、增强检索问答（RAG）以及图像生成。

在架构上，项目采用模块化设计，主要由语音识别模块、语音播报模块、对话处理模块、检索增强模块和图像生成模块组成，并通过对话分类器实现任务自动分流。同时，系统集成日志记录功能，支持运行数据与对话内容的持久化存储，便于调试与分析。

该系统可实现持续的多轮语音交互，并支持通过语音触发知识库问答或生成图片等扩展功能。整体架构灵活，给多个功能的拓展提供了接口及模板，可进一步扩展至更多模态（视频、知识图谱可视化等），具备良好的应用前景与二次开发价值。

本次项目开发时间较短，存在着一定的不足和局限性，敬请阁下提出宝贵的意见。感谢使用！😎

### 程序运行说明

本项目主程序为main.py，主要功能脚本集成在Module_scripts文件夹下。

💡💡**运行程序前注意**💡💡

安装所有requirements.txt中的依赖，指定模型调用url和你的API-key。

其中url和API-key可直接在系统环境变量中设置，分别命名为OPENAI_API_URL和OPENAI_API_KEY。也可直接在main.py下的url和key中直接指定。

此外，根据调用API所支持的模型列表，在model_name中写入所选用的模型。

完成以上事项后，即可点击Run 'main'运行程序。



# 🔑 Program Operation Instructions and Introduction

### Project Introduction

This project designs and implements an intelligent agent system based on voice interaction. Users can have natural conversations with the system through voice. The core functions of the system include speech recognition (Whisper), speech synthesis (pyttsx3), large language model dialogue (LLM), enhanced retrieval question answering (RAG), and image generation.

In terms of architecture, the project adopts a modular design, primarily consisting of a speech recognition module, a speech broadcast module, a dialogue processing module, a retrieval enhancement module, and an image generation module. It achieves automatic task distribution through a dialogue classifier. Additionally, the system integrates a logging function, supporting the persistent storage of operational data and dialogue content, facilitating debugging and analysis.

The system can achieve continuous multi-round voice interaction, and supports extended functions such as triggering knowledge base Q&A or generating images through voice. The overall architecture is flexible, providing interfaces and templates for the expansion of multiple functions, which can be further extended to more modalities (video, knowledge graph visualization, etc.). It has good application prospects and secondary development value.

Due to the short development time of this project, there are certain deficiencies and limitations. We kindly request your valuable feedback. Thank you for using it! 😎

### Program Operation Instructions

The main program of this project is main.py, and the main functional scripts are integrated in the Module_scripts folder.

💡💡**Attention before running the program**💡💡

Install all dependencies listed in requirements.txt, specify the model invocation URL and your API-key.

The URL and API key can be set directly in the system environment variables, named OPENAI_API_URL and OPENAI_API_KEY respectively. Alternatively, they can be specified directly in the `url` and `key` variables under `main.py`.

In addition, according to the list of models supported by the calling API, write the selected model in model_name.

After completing the above steps, you can click Run 'main' to run the program.
