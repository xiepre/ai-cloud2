from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Request(BaseModel):
    message: str

@app.get("/")
def home():
    return {"msg": "OK"}

@app.post("/chat")
def chat(req: Request):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "你是一個聰明、直接的AI助手"},
            {"role": "user", "content": req.message}
        ]
    )
    return {"response": response.choices[0].message.content}
    from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"msg": "OK"}

@app.post("/chat")
def chat(data: dict):
    user_message = data.get("message")

    return {
        "reply": f"你說的是：{user_message}"
    }
