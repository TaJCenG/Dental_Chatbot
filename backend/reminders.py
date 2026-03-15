from datetime import datetime, timedelta
from database import SessionLocal
from models import Appointment
from notifications import send_whatsapp

def send_reminders():

    db = SessionLocal()

    tomorrow = (datetime.now() + timedelta(days=1)).date()

    appointments = db.query(Appointment).all()

    for a in appointments:

        if a.date == str(tomorrow):

            message = f"Reminder: Appointment tomorrow at {a.time}"

            send_whatsapp(a.phone, message)