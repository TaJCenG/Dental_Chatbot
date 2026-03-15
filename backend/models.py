from sqlalchemy import Column, Integer, String
from database import Base

class Appointment(Base):

    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    phone = Column(String)
    problem = Column(String)
    date = Column(String)
    time = Column(String)
    status = Column(String, default="scheduled")
    review_sent = Column(Integer, default=0)


class Admin(Base):

    __tablename__ = "admins"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    password = Column(String)