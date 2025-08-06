import os
from dotenv import load_dotenv

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.llms.langchain import LangChainLLM

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.language_models.chat_models import BaseChatModel

# Load environment variables
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("Missing GOOGLE_API_KEY in .env")

# Global variables (loaded once)
_query_engine = None


def init_doc_engine() -> None:
    """
    Initializes the document engine (loads data, creates index, builds query engine).
    Runs only once, sets global _query_engine.
    """
    global _query_engine

    if _query_engine is not None:
        return  # already initialized

    # 1. Set up Gemini model via LangChain
    gemini_model: BaseChatModel = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        temperature=0.7,
        google_api_key=GOOGLE_API_KEY,
    )

    # 2. Wrap in LlamaIndex-compatible LLM
    llama_llm = LangChainLLM(llm=gemini_model)

    # 3. Load and index documents
    documents = SimpleDirectoryReader("data").load_data()
    index = VectorStoreIndex.from_documents(documents, llm=llama_llm)

    # 4. Build query engine
    _query_engine = index.as_query_engine()


def query_documents(question: str) -> str:
    """
    Queries the document index with a question and returns the response.
    """
    if _query_engine is None:
        init_doc_engine()

    response = _query_engine.query(question)
    return str(response)


# Optional: test query
if __name__ == "__main__":
    q = "What are common symptoms of depression?"
    a = query_documents(q)
    print("Q:", q)
    print("A:", a)
