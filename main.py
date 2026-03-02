from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, Field, select
from database import get_session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timezone
from models import *
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"Hello": "FastAPI works!"}

class OrderItemCreate(BaseModel):
    cloth_type_id: int
    quantity: int

class OrderCreate(BaseModel):
    order_items: List[OrderItemCreate] = Field(alias="orderItems")
    member_id: Optional[str] = Field(alias="memberId")
    phone_number: Optional[str] = Field(alias="phoneNumber")
    expected_pickup_time: datetime = Field(alias="expectedPickupTime")

@app.post("/order")
def post_order(order: OrderCreate, session: Session = Depends(get_session)):

    order_cloth_type_id = [item.cloth_type_id for item in order.order_items]
    cloth_types = session.exec(select(ClothType).where(ClothType.cloth_type_id.in_(order_cloth_type_id))).all()

    price_map = {
        ct.cloth_type_id: ct.default_price
        for ct in cloth_types
    }

    total_price = 0
    order_item_db = []

    for cloth in order.order_items:
        cloth_price = price_map[cloth.cloth_type_id]
        subtotal = cloth.quantity * cloth_price
        total_price += subtotal

        order_item = OrderItem(
            cloth_type_id=cloth.cloth_type_id,
            quantity=cloth.quantity,
            price_per_piece=cloth_price,
        )
        order_item_db.append(order_item)  

    order_db = Order(
        member_id=order.member_id,
        total_price=total_price,
        expected_pickup_time=order.expected_pickup_time,
        phone_number=order.phone_number
    )

    order_db.items = order_item_db

    session.add(order_db)
    session.commit()

    return order_item_db
    
@app.get("/orders")
def get_orders(session: Session=Depends(get_session)):
    orders = session.exec(select(Order)).all()

    return orders

@app.get("/order/{order_id}")
def get_order_by_id(order_id: int, session: Session=Depends(get_session)):
    order = session.exec(select(Order).where(Order.order_id == order_id)).first()

    if order is None:
        print("Raise error")
        raise HTTPException(status_code=404, detail="Order not found")

    return order

@app.get("/clothtype")
def get_cloth_type_information(session: Session=Depends(get_session)):
    cloth_type_data = session.exec(select(ClothType)).all()

    return cloth_type_data