from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

events = [
    {"name": "Event1", "availableTickets": 100, "eventDate": "01.01.2001", "ticketsBooked": 0},
    {"name": "Event2", "availableTickets": 200, "eventDate": "02.02.2002", "ticketsBooked": 0},
    {"name": "Event3", "availableTickets": 300, "eventDate": "03.03.2003", "ticketsBooked": 0},
    {"name": "Event4", "availableTickets": 400, "eventDate": "04.04.2004", "ticketsBooked": 0}
]

my_booked_events = []

class Event(BaseModel):
    name: str
    availableTickets: int
    eventDate: str
    ticketsBooked: int

class AmountTickets(BaseModel):
    name: str
    ticketsBooked: int

app = FastAPI()

@app.get("/events/")
def listEvents():
    return events

@app.get("/events/{event_id}/book")
def bookTicket(event_id: int):
    if event_id <0 or event_id>= len(events):
        raise HTTPException(status_code=409, detail="Event not found")

    bookedEvent = events[event_id]
    if bookedEvent["availableTickets"] <=0:
        raise HTTPException(status_code=409, detail="Event sold out")
    
    bookedEvent["availableTickets"] -= 1
    bookedEvent["ticketsBooked"] += 1

    my_booked_events.append({
        "event_id": event_id,
        "name": bookedEvent["name"],
        "eventDate": bookedEvent["eventDate"]
    })

    return {
        "message": "Ticket booked successfully",
        "event": bookedEvent
    }

@app.get("/my-bookings")
def list_my_bookings():
    return my_booked_events

@app.post("/events")
def create_event(data: Event):
    events.append(data)
    return data

@app.delete("/events/{event_id}")
def delete_event(event_id: int):
    event = events[event_id]
    events.pop(event_id)
    return {"deleted": event}

@app.get("/events/{event_id}/ticketsBooked", response_model=AmountTickets)
def get_amount_tickets(event_id: int):
    event = events[event_id]
    return event