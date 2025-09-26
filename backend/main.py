# backend/main.py
# imports of outside functions
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn


# imports from functions
from log_dopamine_event import classify_event_with_ai



app = FastAPI()



# /api
class UserInput(BaseModel):
    input: str

@app.post("/api")
def process_input(user_input: UserInput):
    # later: call your ai_router / dopamine logger here
    return {"output": f"AI got your message: {user_input.input}"}

# /classify
class EventRequest(BaseModel):
    event: str

print("Raw LLM output:", response)


@app.post("/classify")
def classify_event(req: EventRequest):
    result = classify_event_with_ai(req.event)
    return {"classification": result}


# run main.py
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
