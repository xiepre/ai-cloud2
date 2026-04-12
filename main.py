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
