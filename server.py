import json
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load knowledge base
with open("knowledge.json", "r") as f:
    knowledge = json.load(f)

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "").lower()

    # Find the best answer
    for key in knowledge:
        if key in user_message:
            return {"reply": knowledge[key]}

    # Default fallback answer
    return {"reply": "I'm not sure about that yet, but I'm learning! 😊"}
