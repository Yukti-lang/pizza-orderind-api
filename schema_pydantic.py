import os
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import Optional

load_dotenv()
sec_key = os.getenv("JWT_SECRET_KEY")


class Pizza(BaseModel):
    id: int
    name: str
    price: float
    description: str
    category: str

class SignUser(BaseModel):
    # id:Optional[int]
    username:str
    email: str
    password: str
    # is_staff: Optional[bool]
    # is_active: Optional[bool]

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "username": "john_doe",
                "email": "john@gmail.com",
                "password":"password"
            }
        }

class Order(BaseModel):
    qty : int
    flavour : str
    pizza_size : str

class Order_response(BaseModel):
    id: int
    qty: int
    status: str
    pizza_size: str
    flavour: str
    user_id: int

class Update_Model(BaseModel):
    qty:Optional[int] = None
    pizza_size:Optional[str] = None
    flavour:Optional[str] = None

class Update_StatusModel(BaseModel):
    status:Optional[str] = "PENDING"

class Settings(BaseModel):
    authjwt_secret_key: str = sec_key

class LoginUser(BaseModel):
    username: str
    password: str
