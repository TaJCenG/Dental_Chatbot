from fastapi import FastAPI, HTTPException
from database import Base, engine, SessionLocal
from models import Appointment, Admin
from schemas import BookingRequest, LoginRequest, ChatRequest
from auth import verify_password, create_token, verify_token
from notifications import send_whatsapp
from ai_chat import ask_ai
from apscheduler.schedulers.background import BackgroundScheduler
from reminders import send_reminders
from auth import hash_password
Base.metadata.create_all(bind=engine)

app = FastAPI()

scheduler = BackgroundScheduler()
scheduler.add_job(send_reminders, "interval", minutes=5)
scheduler.start()


@app.post("/login")
def login(data: LoginRequest):

    db = SessionLocal()

    admin = db.query(Admin).filter(
        Admin.username == data.username
    ).first()

    if not admin:
        raise HTTPException(status_code=401)

    if not verify_password(data.password, admin.password):
        raise HTTPException(status_code=401)

    token = create_token(admin.username)

    return {"token": token}


@app.post("/book")
def book(data: BookingRequest):

    db = SessionLocal()

    existing = db.query(Appointment).filter(
        Appointment.date == data.date,
        Appointment.time == data.time
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Slot already booked"
        )

    appointment = Appointment(**data.dict())

    db.add(appointment)
    db.commit()

    send_whatsapp(
        data.phone,
        f"Appointment confirmed for {data.date} at {data.time}"
    )

    return {"message": "Booked successfully"}


@app.get("/appointments")
def appointments(token: str):

    verify_token(token)

    db = SessionLocal()

    return db.query(Appointment).all()


@app.post("/chat")
def chat(data: ChatRequest):

    reply = ask_ai(data.message)

    return {"reply": reply}

def create_default_admin():

    db = SessionLocal()

    admin = db.query(Admin).filter(
        Admin.username == "admin"
    ).first()

    if not admin:

        new_admin = Admin(
            username="admin",
            password=hash_password("admin123")
        )

        db.add(new_admin)
        db.commit()

        print("Default admin created")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)