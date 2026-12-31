import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base
load_dotenv()

db_url = os.getenv("DATABASE_URL")
engine = create_engine(db_url, echo=True)

SessionLocal = sessionmaker()

Base = declarative_base()

def get_db():
    db = SessionLocal(bind=engine)
    try:
        yield db
    finally:
        db.close()