from fastapi import FastAPI

events = [
    {"name": "Event1", "availableTickets": 100, "eventDate": "01.01.2001"},
    {"name": "Event2", "availableTickets": 200, "eventDate": "02.02.2002"},
    {"name": "Event3", "availableTickets": 300, "eventDate": "03.03.2003"},
    {"name": "Event4", "availableTickets": 400, "eventDate": "04.04.2004"}
]

app = FastAPI()

@app.get("/")
async def hello():
    return {"message": "Hello world"}