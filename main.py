from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title='Message reply api')

class msgRequest(BaseModel):
    message: str

@app.get("/")
def getreply():
    return {
        "reply":"this is a test api"
    }

@app.post("/reply")
def reply(req: msgRequest):
    return {
        "reply":f"You said {req.message} !"
    }