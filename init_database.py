from models import *
from database import engine, create_database
from fastapi import Depends
from sqlmodel import Session
import time


def init_database():
    with Session(engine) as session:
        cloth_type1 = ClothType(name="Shirt", default_price=15.0)
        cloth_type2 = ClothType(name="Pants", default_price=20.0)
        cloth_type3 = ClothType(name="Suite", default_price=25.0)

        session.add(cloth_type1)
        session.add(cloth_type2)
        session.add(cloth_type3)
        session.commit()

    
if __name__ == "__main__":
    create_database()
    time.sleep(2)
    print("Create database successfully!")
    init_database()
    print("Initialze database successfully!")
