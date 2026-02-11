from fastapi import FastAPI, HTTPException

events = [
    {"name": "Event1", "availableTickets": 100, "eventDate": "01.01.2001", "ticketsBooked": 0},
    {"name": "Event2", "availableTickets": 200, "eventDate": "02.02.2002", "ticketsBooked": 0},
    {"name": "Event3", "availableTickets": 300, "eventDate": "03.03.2003", "ticketsBooked": 0},
    {"name": "Event4", "availableTickets": 400, "eventDate": "04.04.2004", "ticketsBooked": 0}
]

my_booked_events = []

app = FastAPI()

@app.get("/events/")
def listEvents():
    return events

@app.get("/events/{event_id}/book")
def bookTicket(event_id: int):
    #TODO implement error if event id out of bounds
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