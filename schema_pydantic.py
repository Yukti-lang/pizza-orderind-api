from pydantic import BaseModel
from typing import Optional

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
    qty : str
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
    authjwt_secret_key: str = '0711a99ff8905ba5e0799d1ac9d987583f80f838bfd59e153f7a7c5dd610c34b'

class LoginUser(BaseModel):
    username: str
    password: str