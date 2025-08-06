from fastapi import FastAPI
import uvicorn
import langchain
from app.doc_engine import query_documents
from app.chat_engine import get_response
from app.crisis import contains_crisis_keywords, SAFETY_MESSAGE, CRISIS_KEYWORDS
from app.logger import log_chat
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
from app.models import ChatRequests

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {
        "message": "welcome to AI powered Mental health chatbot powered by GEMINI & LLama Index"
    }

@app.post("/chat")
def chat_with_memory(request: ChatRequests):
    session_id = request.session_id
    user_query = request.query

    if contains_crisis_keywords(user_query):
        log_chat(session_id, user_query, SAFETY_MESSAGE, is_crisis=True)
        return {"response": SAFETY_MESSAGE}

    # Normal query
    response = get_response(session_id, user_query)
    log_chat(session_id, user_query, response, is_crisis=False)
    return {"response": response}


@app.post("/doc-chat")
def chat_with_documents(request: ChatRequests):
    response = query_documents(request.query)
    return {"response": response}
