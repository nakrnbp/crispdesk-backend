from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, timezone
from typing import Optional, List

class Order(SQLModel, table=True):
    __tablename__ = "orders"
    order_id: int | None = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    total_price: float 
    expected_pickup_time: datetime
    phone_number: Optional[str] = None
    # Foreign Key
    member_id: int | None = Field(default=None, foreign_key='member.member_id')
    # Relationship
    items: List['OrderItem'] = Relationship(back_populates="order")
    member: Optional['Member'] = Relationship(back_populates="orders")

class Member(SQLModel, table=True):
    member_id: int | None = Field(primary_key=True)
    name: str
    contract_piece: int 
    remaining_piece: int
    phone_number: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    # Relationship
    orders: List['Order'] = Relationship(back_populates="member")

class ClothType(SQLModel, table=True):
    cloth_type_id: Optional[int] = Field(primary_key=True)
    name: str 
    default_price: float
    # Relationship
    items: List['OrderItem'] = Relationship(back_populates="cloth_type")

class OrderItem(SQLModel, table=True):
    order_item_id: int | None = Field(default=None, primary_key=True)
    cloth_type_id: int = Field(foreign_key="clothtype.cloth_type_id")
    quantity: int
    price_per_piece: float
    # Foreign Key
    order_id: int = Field(foreign_key='orders.order_id')
    # Relationship
    order: Order = Relationship(back_populates="items")
    cloth_type: ClothType = Relationship(back_populates="items")




