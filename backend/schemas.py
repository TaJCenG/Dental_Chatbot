from pydantic import BaseModel

class BookingRequest(BaseModel):

    name: str
    phone: str
    problem: str
    date: str
    time: str


class LoginRequest(BaseModel):

    username: str
    password: str


class ChatRequest(BaseModel):

    message: str