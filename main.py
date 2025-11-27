# main.py

from fastapi import FastAPI
from pydantic import BaseModel
from agent.agent_logic import agent_response

app = FastAPI(title="AI Question-Answer Helper")

class UserMessage(BaseModel):
    message: str

@app.post("/chat")
def chat_endpoint(data: UserMessage):
    reply = agent_response(data.message)
    return {"response": reply}


"""
Run this using:
uvicorn main:app --reload
"""
