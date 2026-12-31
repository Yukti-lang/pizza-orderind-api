from database_conn import Base
from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey
from sqlalchemy_utils import ChoiceType
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)
    password = Column("hashed_password", nullable = True)
    is_staff = Column(Boolean, default=False)
    is_active = Column(Boolean, default=False)
    orders = relationship("Orders", back_populates="user")


    def __repr__(self):
        return f"<User {self.username}>"

class Orders(Base):
    ORDER_STATUS = (
        ("PENDING", "pending"),
        ("IN-TRANSIT", "in-transit"),
        ("DELIVERED", "delivered"),
    )
    PIZZA_SIZE = (
        ("SMALL", "small"),
        ("MEDIUM", "medium"),
        ("LARGE", "large"),
        ("EXTRA-LARGE", "extra-large")
    )

    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    qty = Column(Integer, nullable=False)
    status = Column(ChoiceType(ORDER_STATUS), default="PENDING")
    pizza_size = Column(ChoiceType(PIZZA_SIZE), nullable=False)
    flavour = Column(String, nullable = False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    user = relationship("User", back_populates="orders")


    def __repr__(self):
        return f"<Order {self.id}>"