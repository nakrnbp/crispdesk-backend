from sqlmodel import create_engine, SQLModel, Session
import time

from models import *

# dialect+driver://username:password@host:port/database
postgres_url = "postgresql://user:1234@postgres:5432/laundry_db"
engine = create_engine(postgres_url)

def create_database():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

if __name__ == "__main__":
    create_database()
    time.sleep(2)
    print("Create database successfully!")