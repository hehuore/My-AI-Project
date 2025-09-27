import os
from typing import List, Optional

# 安装依赖示例:
# pip install langchain openai chromadb tiktoken  # 或 pip install langchain faiss-cpu chromadb
# 如果使用本地嵌入模型，可以替换 embeddings 的实现

def get_openai_api_key(key: Optional[str] = None):
    if key:
        return key
    return os.getenv("OPENAI_API_KEY")

# -------- 基本流程：1) 文档切分 & 向量化  2) 存入向量库  3) 检索 + LLM 生成 --------
def ingest_documents(file_paths: List[str], persist_directory: str = "chroma_db", openai_api_key: Optional[str] = None):
    """
    将本地文档（txt/pdf/md） ingest 到 Chroma 向量库并持久化。
    因为开发时间紧迫，这里只给出常见流程，pdf 解析建议用 pypdf 或 pdfplumber；文本切分用 langchain.text_splitter。
    """
    # 延迟导入，避免未安装时报错，如已安装敬请忽视此条注释
    from langchain.document_loaders import TextLoader, PyPDFLoader, UnstructuredFileLoader
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    from langchain.embeddings import OpenAIEmbeddings
    from langchain.vectorstores import Chroma

    api_key = get_openai_api_key(openai_api_key)
    embeddings = OpenAIEmbeddings(openai_api_key=api_key)

    all_docs = []
    for p in file_paths:
        if p.lower().endswith(".pdf"):
            loader = PyPDFLoader(p)
        elif p.lower().endswith(".txt") or p.lower().endswith(".md"):
            loader = TextLoader(p, encoding="utf-8")
        else:
            loader = UnstructuredFileLoader(p)  # fallback
        docs = loader.load()
        all_docs.extend(docs)

    # 切分
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = splitter.split_documents(all_docs)

    # 存入 Chroma
    vectordb = Chroma.from_documents(documents=docs, embedding=embeddings, persist_directory=persist_directory)
    vectordb.persist()
    return vectordb


class RAGAgent:
    def __init__(self, persist_directory: str = "chroma_db", openai_api_key: Optional[str] = None, llm_model="gpt-3.5-turbo"):
        """
        RAG Agent 使用 Chroma 向量库 + OpenAI Embeddings + OpenAI LLM 做检索增强生成。
        若阁下想用本地 embeddings 或本地 LLM，替换 embeddings / llm 的实现。
        """
        from langchain.embeddings import OpenAIEmbeddings
        from langchain.vectorstores import Chroma
        from langchain.chat_models import ChatOpenAI
        from langchain.chains import RetrievalQA

        self.api_key = get_openai_api_key(openai_api_key)
        self.embeddings = OpenAIEmbeddings(openai_api_key=self.api_key)
        # 从硬盘载入chroma
        self.vectordb = Chroma(persist_directory=persist_directory, embedding_function=self.embeddings)
        # LLM（生成器）
        self.llm = ChatOpenAI(model_name=llm_model, temperature=0.2, openai_api_key=self.api_key)
        # RetrievalQA chain：检索后由 LLM 生成
        self.retriever = self.vectordb.as_retriever(search_kwargs={"k": 4})
        self.chain = RetrievalQA.from_chain_type(llm=self.llm, chain_type="stuff", retriever=self.retriever)

    def answer(self, query: str) -> str:
        """
        使用 RAG 获取答案。返回字符串回答。
        """
        # 可在这里添加日志、来源引用、trace
        answer = self.chain.run(query)
        return answer

    def retrieve_documents(self, query: str, k: int = 5):
        """
        只做检索（返回文本片段），方便展示来源。
        """
        docs = self.retriever.get_relevant_documents(query)[:k]
        return docs
