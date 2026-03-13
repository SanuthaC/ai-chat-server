from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import ollama

app = FastAPI()

class Message(BaseModel):
    text: str

@app.get("/")
def home():
    return FileResponse("chat.html")

@app.post("/chat")
def chat(msg: Message):
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": msg.text}]
    )

    return {"reply": response["message"]["content"]}