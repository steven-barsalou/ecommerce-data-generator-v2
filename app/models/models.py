
from sqlmodel import SQLModel, Field, func
from sqlalchemy import BigInteger, Column, DateTime, text, ForeignKey
from datetime import date, datetime
from decimal import Decimal

import json

class Customer(SQLModel, table=True):
    __tablename__ = "customers" # type: ignore
 
    id: int | None = Field(sa_column=Column(BigInteger(), primary_key=True, autoincrement=True)) 
    first_name: str = Field(min_length=1, max_length=50)
    last_name: str = Field(min_length=1, max_length=50)
    email: str = Field(min_length=5, max_length=200, unique=True, index=True)
    phone_country_code: str = Field(min_length=1, max_length=4)
    phone_number: str = Field(min_length=1, max_length=20)
    date_of_birth: date
    address: str = Field(min_length=5, max_length=200)
    city: str = Field(min_length=2, max_length=50)
    state: str = Field(min_length=2, max_length=10)
    postal_code: str = Field(min_length=2, max_length=10)
    country_code: str = Field(min_length=2, max_length=20)
    created_timestamp: datetime | None = Field(sa_column=Column(DateTime(timezone=True), nullable=False, server_default=text("(now() at time zone 'utc')")))

    def __init__(self, first_name, last_name, email, phone_country_code, phone_number, date_of_birth, address, city, state, postal_code, country_code, id=None, created_timestamp=None):
        if id:
            self.id = id    
        if created_timestamp:
            self.created_timestamp = created_timestamp
        
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone_country_code = phone_country_code
        self.phone_number = phone_number
        self.date_of_birth = date_of_birth
        self.address = address
        self.city = city
        self.state = state
        self.postal_code = postal_code
        self.country_code = country_code
        
    def __repr__(self) -> str:
        return json.dumps(self)
 
 
class Supplier(SQLModel, table=True):
    __tablename__ = "suppliers" # type: ignore
        
    id: int | None = Field(sa_column=Column(BigInteger(), primary_key=True, autoincrement=True)) 
    name: str = Field(min_length=1, max_length=255)
    email: str = Field(min_length=5, max_length=200, unique=True, index=True)
    phone_number: str = Field(min_length=1, max_length=20)
    address: str = Field(min_length=5, max_length=200)
    city: str = Field(min_length=2, max_length=50)
    state: str = Field(min_length=2, max_length=10)
    postal_code: str = Field(min_length=2, max_length=10)
    country_code: str = Field(min_length=2, max_length=20)
    created_timestamp: datetime | None = Field(sa_column=Column(DateTime(timezone=True), nullable=False, server_default=text("(now() at time zone 'utc')")))
    
    def __init__(self, name, email, phone_number, address, city, state, postal_code, country_code, id=None, created_timestamp=None):
        if id:
            self.id = id    
        if created_timestamp:
            self.created_timestamp = created_timestamp
        
        self.name = name
        self.email = email
        self.phone_number = phone_number
        self.address = address
        self.city = city
        self.state = state
        self.postal_code = postal_code
        self.country_code = country_code
        
    def __repr__(self) -> str:
        return json.dumps(self)


class Product(SQLModel, table=True):
    __tablename__ = 'products' # type: ignore
    
    id: int | None = Field(sa_column=Column(BigInteger(), primary_key=True, autoincrement=True)) 
    supplier_id: int = Field(sa_column=Column(BigInteger(), ForeignKey("suppliers.id")))
    supplier_mpn: str = Field(min_length=1, max_length=50)
    name: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=5, max_length=2000)
    price: Decimal = Field(decimal_places=2)
    logical_delete: bool = Field(default=False)
    created_timestamp: datetime | None = Field(sa_column=Column(DateTime(timezone=True), nullable=False, server_default=text("(now() at time zone 'utc')")))
           
    def __init__(self, supplier_id, supplier_mpn, name, description, price, id = None, logical_delete = False, created_timestamp = None):
        if id:
            self.id = id    
        if created_timestamp:
            self.created_timestamp = created_timestamp
        if logical_delete:
            self.logical_delete = logical_delete
                
        self.supplier_id = supplier_id
        self.supplier_mpn = supplier_mpn
        self.name = name
        self.description = description
        self.price = price
        
    def __repr__(self):
        return json.dumps(self)
    
class OrderHeader(SQLModel, table=True):
    __tablename__ = 'order_headers' # type: ignore
    
    id: int | None = Field(sa_column=Column(BigInteger(), primary_key=True, autoincrement=True)) 
    customer_id: int = Field(sa_column=Column(BigInteger(), ForeignKey("customers.id")))
    created_timestamp: datetime | None = Field(sa_column=Column(DateTime(timezone=True), nullable=False, server_default=text("(now() at time zone 'utc')")))
    
    def __init__(self, customer_id, id = None, created_timestamp = None):
        if id:
            self.id = id    
        if created_timestamp:
            self.created_timestamp = created_timestamp
                    
        self.customer_id = customer_id
        
    def __repr__(self):
        return json.dumps(self)    
    
class OrderLine(SQLModel, table=True):
    __tablename__ = 'order_lines' # type: ignore
    
    id: int | None = Field(sa_column=Column(BigInteger(), primary_key=True, autoincrement=True)) 
    order_header_id: int = Field(sa_column=Column(BigInteger(), ForeignKey("order_headers.id")))  
    product_id: int = Field(sa_column=Column(BigInteger(), ForeignKey("products.id")))
    quantity_ordered: int
    quantity_shipped: int = Field(default=0)
    unit_price: Decimal = Field(decimal_places=2)
    
    def __init__(self, order_header_id, product_id, quantity_ordered, quantity_shipped, unit_price, id = None, created_timestamp=None):
        if id:
            self.id = id    
        if created_timestamp:
            self.created_timestamp = created_timestamp
                            
        self.order_header_id = order_header_id
        self.product_id = product_id
        self.quantity_ordered = quantity_ordered
        self.quantity_shipped = quantity_shipped
        self.unit_price = unit_price
        
    def __repr__(self):
        return json.dumps(self)           