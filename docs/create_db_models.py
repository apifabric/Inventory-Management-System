# using resolved_model self.resolved_model FIXME
# created from response, to create create_db_models.sqlite, with test data
#    that is used to create project
# should run without error in manager 
#    if not, check for decimal, indent, or import issues

import decimal
import logging
import sqlalchemy
from sqlalchemy.sql import func 
from decimal import Decimal
from logic_bank.logic_bank import Rule
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, DateTime, Numeric, Boolean, Text, DECIMAL
from sqlalchemy.types import *
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from datetime import date   
from datetime import datetime
from typing import List


logging.getLogger('sqlalchemy.engine.Engine').disabled = True  # remove for additional logging

Base = declarative_base()  # from system/genai/create_db_models_inserts/create_db_models_prefix.py


from sqlalchemy.dialects.sqlite import *

class Product(Base):
    """description: Represents the products available for sale, registered with unique barcodes."""
    __tablename__ = 'product'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(String)
    barcode = Column(String, nullable=False)

class Stock(Base):
    """description: Represents the quantity of each product available in stock."""
    __tablename__ = 'stock'
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey('product.id'), nullable=False)
    quantity = Column(Integer, nullable=False)

class Sale(Base):
    """description: Represents a sale transaction for a product with the quantity sold."""
    __tablename__ = 'sale'
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey('product.id'), nullable=False)
    date_sold = Column(Date)
    quantity_sold = Column(Integer, nullable=False)

class Notification(Base):
    """description: Stores notifications sent to users regarding product stock status."""
    __tablename__ = 'notification'
    id = Column(Integer, primary_key=True, autoincrement=True)
    message = Column(String, nullable=False)
    date_created = Column(Date, nullable=False)

class User(Base):
    """description: Represents system users who interact with the inventory system."""
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    phone = Column(String, unique=True)

class Restock(Base):
    """description: Records restocking actions for each product."""
    __tablename__ = 'restock'
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey('product.id'), nullable=False)
    date_restocked = Column(Date)
    quantity_restocked = Column(Integer, nullable=False)

class BarcodeScan(Base):
    """description: Represents each time a barcode is scanned to update stock information."""
    __tablename__ = 'barcodescan'
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey('product.id'), nullable=False)
    date_scanned = Column(Date, nullable=False)

class Supplier(Base):
    """description: Stores information about suppliers providing products to stock."""
    __tablename__ = 'supplier'
    id = Column(Integer, primary_key=True, autoincrement=True)
    company_name = Column(String, nullable=False)
    contact_name = Column(String)
    contact_email = Column(String, nullable=False)

class ProductCategory(Base):
    """description: Categories for organizing products into types like groceries, electronics, etc."""
    __tablename__ = 'productcategory'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(String)

class InventoryAlertSetting(Base):
    """description: Settings for alerting users when product stock falls below a specific threshold."""
    __tablename__ = 'inventoryalertsetting'
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey('product.id'), nullable=False)
    alert_threshold = Column(Integer, nullable=False)

class Chat(Base):
    """description: Chat interaction logs between the system and the user regarding stock notifications."""
    __tablename__ = 'chat'
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    message = Column(String, nullable=False)
    date_sent = Column(Date)

class StockTransaction(Base):
    """description: Records all transactions involving stock increases and decreases."""
    __tablename__ = 'stocktransaction'
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey('product.id'), nullable=False)
    transaction_type = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    transaction_date = Column(Date)


# end of model classes


try:
    
    
    # ALS/GenAI: Create an SQLite database
    import os
    mgr_db_loc = True
    if mgr_db_loc:
        print(f'creating in manager: sqlite:///system/genai/temp/create_db_models.sqlite')
        engine = create_engine('sqlite:///system/genai/temp/create_db_models.sqlite')
    else:
        current_file_path = os.path.dirname(__file__)
        print(f'creating at current_file_path: {current_file_path}')
        engine = create_engine(f'sqlite:///{current_file_path}/create_db_models.sqlite')
    Base.metadata.create_all(engine)
    
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ALS/GenAI: Prepare for sample data
    
    
    session.commit()
    product1 = Product(id=1, name="Oil Bottle", description="500ml Cooking Oil", barcode="1234567890123")
    product2 = Product(id=2, name="Flour Pack", description="1kg All-purpose Flour", barcode="9876543210987")
    stock1 = Stock(id=1, product_id=1, quantity=5)
    stock2 = Stock(id=2, product_id=2, quantity=10)
    sale1 = Sale(id=1, product_id=1, date_sold=date(2023, 2, 15), quantity_sold=5)
    sale2 = Sale(id=2, product_id=2, date_sold=date(2023, 1, 20), quantity_sold=2)
    notification1 = Notification(id=1, message="Stock for product Oil Bottle is depleted.", date_created=date(2023, 2, 15))
    notification2 = Notification(id=2, message="Stock for product Flour Pack is below threshold.", date_created=date(2023, 1, 21))
    restock1 = Restock(id=1, product_id=1, date_restocked=date(2023, 2, 16), quantity_restocked=10)
    restock2 = Restock(id=2, product_id=2, date_restocked=date(2023, 1, 25), quantity_restocked=15)
    barcodeScan1 = BarcodeScan(id=1, product_id=1, date_scanned=date(2023, 2, 15))
    barcodeScan2 = BarcodeScan(id=2, product_id=2, date_scanned=date(2023, 1, 18))
    
    
    
    session.add_all([product1, product2, stock1, stock2, sale1, sale2, notification1, notification2, restock1, restock2, barcodeScan1, barcodeScan2])
    session.commit()
    # end of test data
    
    
except Exception as exc:
    print(f'Test Data Error: {exc}')
