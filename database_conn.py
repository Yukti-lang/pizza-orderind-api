from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

db_url = "postgresql://postgres:Postgres%40123@localhost:5432/Pizza"
engine = create_engine(db_url, echo=True)

SessionLocal = sessionmaker()

Base = declarative_base()

def get_db():
    db = SessionLocal(bind=engine)
    try:
        yield db
    finally:
        db.close()