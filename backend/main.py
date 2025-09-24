# backend/main.py
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class UserInput(BaseModel):
    input: str

@app.post("/api")
def process_input(user_input: UserInput):
    # later: call your ai_router / dopamine logger here
    return {"output": f"AI got your message: {user_input.input}"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
