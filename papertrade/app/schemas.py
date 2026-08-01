from pydantic import BaseModel, EmailStr
from datetime import datetime
from .models import TransactionType


# ---------- Auth ----------
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    balance: float

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    username: str
    password: str


# ---------- Trading ----------
class TradeRequest(BaseModel):
    symbol: str
    quantity: int


class HoldingOut(BaseModel):
    symbol: str
    quantity: int
    avg_buy_price: float

    class Config:
        from_attributes = True


class TransactionOut(BaseModel):
    symbol: str
    type: TransactionType
    quantity: int
    price: float
    timestamp: datetime

    class Config:
        from_attributes = True