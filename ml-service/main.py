from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Ticketrequest(BaseModel):
    description : str
@app.post("/predict")

def classify_ticket(ticket : Ticketrequest):
    clean_txt = ticket.description.lower()
    is_urgent = "down" in clean_txt
    if is_urgent :
        severity = "p1"
    else:
        severity = "p2"

    return{
        "severity": severity,
        "team": "Backend-Infra"
    }    
