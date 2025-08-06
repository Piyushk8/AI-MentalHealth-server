from pydantic import BaseModel

class ChatRequests(BaseModel):
    session_id:str
    query:str