# coding: utf-8
from sqlalchemy import DECIMAL, DateTime  # API Logic Server GenAI assist
from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

########################################################################################################################
# Classes describing database for SqlAlchemy ORM, initially created by schema introspection.
#
# Alter this file per your database maintenance policy
#    See https://apilogicserver.github.io/Docs/Project-Rebuild/#rebuilding
#
# Created:  August 04, 2025 04:37:46
# Database: sqlite:////tmp/tmp.FJRqxnkNAA-01K1SNWF9FBG8G0F1RKHR76ZPY/Inventory_Management_System/database/db.sqlite
# Dialect:  sqlite
#
# mypy: ignore-errors
########################################################################################################################
 
from database.system.SAFRSBaseX import SAFRSBaseX, TestBase
from flask_login import UserMixin
import safrs, flask_sqlalchemy, os
from safrs import jsonapi_attr
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from sqlalchemy.sql.sqltypes import NullType
from typing import List

db = SQLAlchemy() 
Base = declarative_base()  # type: flask_sqlalchemy.model.DefaultMeta
metadata = Base.metadata

#NullType = db.String  # datatype fixup
#TIMESTAMP= db.TIMESTAMP

from sqlalchemy.dialects.sqlite import *

if os.getenv('APILOGICPROJECT_NO_FLASK') is None or os.getenv('APILOGICPROJECT_NO_FLASK') == 'None':
    Base = SAFRSBaseX   # enables rules to be used outside of Flask, e.g., test data loading
else:
    Base = TestBase     # ensure proper types, so rules work for data loading
    print('*** Models.py Using TestBase ***')



class Notification(Base):  # type: ignore
    """
    description: Stores notifications sent to users regarding product stock status.
    """
    __tablename__ = 'notification'
    _s_collection_name = 'Notification'  # type: ignore

    id = Column(Integer, primary_key=True)
    message = Column(String, nullable=False)
    date_created = Column(Date, nullable=False)

    # parent relationships (access parent)

    # child relationships (access children)



class Product(Base):  # type: ignore
    """
    description: Represents the products available for sale, registered with unique barcodes.
    """
    __tablename__ = 'product'
    _s_collection_name = 'Product'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)
    barcode = Column(String, nullable=False)

    # parent relationships (access parent)

    # child relationships (access children)
    BarcodescanList : Mapped[List["Barcodescan"]] = relationship(back_populates="product")
    InventoryalertsettingList : Mapped[List["Inventoryalertsetting"]] = relationship(back_populates="product")
    RestockList : Mapped[List["Restock"]] = relationship(back_populates="product")
    SaleList : Mapped[List["Sale"]] = relationship(back_populates="product")
    StockList : Mapped[List["Stock"]] = relationship(back_populates="product")
    StocktransactionList : Mapped[List["Stocktransaction"]] = relationship(back_populates="product")



class Productcategory(Base):  # type: ignore
    """
    description: Categories for organizing products into types like groceries, electronics, etc.
    """
    __tablename__ = 'productcategory'
    _s_collection_name = 'Productcategory'  # type: ignore

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)



class Supplier(Base):  # type: ignore
    """
    description: Stores information about suppliers providing products to stock.
    """
    __tablename__ = 'supplier'
    _s_collection_name = 'Supplier'  # type: ignore

    id = Column(Integer, primary_key=True)
    company_name = Column(String, nullable=False)
    contact_name = Column(String)
    contact_email = Column(String, nullable=False)

    # parent relationships (access parent)

    # child relationships (access children)



class User(Base):  # type: ignore
    """
    description: Represents system users who interact with the inventory system.
    """
    __tablename__ = 'user'
    _s_collection_name = 'User'  # type: ignore

    id = Column(Integer, primary_key=True)
    username = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    phone = Column(String, unique=True)

    # parent relationships (access parent)

    # child relationships (access children)
    ChatList : Mapped[List["Chat"]] = relationship(back_populates="user")



class Barcodescan(Base):  # type: ignore
    """
    description: Represents each time a barcode is scanned to update stock information.
    """
    __tablename__ = 'barcodescan'
    _s_collection_name = 'Barcodescan'  # type: ignore

    id = Column(Integer, primary_key=True)
    product_id = Column(ForeignKey('product.id'), nullable=False)
    date_scanned = Column(Date, nullable=False)

    # parent relationships (access parent)
    product : Mapped["Product"] = relationship(back_populates=("BarcodescanList"))

    # child relationships (access children)



class Chat(Base):  # type: ignore
    """
    description: Chat interaction logs between the system and the user regarding stock notifications.
    """
    __tablename__ = 'chat'
    _s_collection_name = 'Chat'  # type: ignore

    id = Column(Integer, primary_key=True)
    user_id = Column(ForeignKey('user.id'), nullable=False)
    message = Column(String, nullable=False)
    date_sent = Column(Date)

    # parent relationships (access parent)
    user : Mapped["User"] = relationship(back_populates=("ChatList"))

    # child relationships (access children)



class Inventoryalertsetting(Base):  # type: ignore
    """
    description: Settings for alerting users when product stock falls below a specific threshold.
    """
    __tablename__ = 'inventoryalertsetting'
    _s_collection_name = 'Inventoryalertsetting'  # type: ignore

    id = Column(Integer, primary_key=True)
    product_id = Column(ForeignKey('product.id'), nullable=False)
    alert_threshold = Column(Integer, nullable=False)

    # parent relationships (access parent)
    product : Mapped["Product"] = relationship(back_populates=("InventoryalertsettingList"))

    # child relationships (access children)



class Restock(Base):  # type: ignore
    """
    description: Records restocking actions for each product.
    """
    __tablename__ = 'restock'
    _s_collection_name = 'Restock'  # type: ignore

    id = Column(Integer, primary_key=True)
    product_id = Column(ForeignKey('product.id'), nullable=False)
    date_restocked = Column(Date)
    quantity_restocked = Column(Integer, nullable=False)

    # parent relationships (access parent)
    product : Mapped["Product"] = relationship(back_populates=("RestockList"))

    # child relationships (access children)



class Sale(Base):  # type: ignore
    """
    description: Represents a sale transaction for a product with the quantity sold.
    """
    __tablename__ = 'sale'
    _s_collection_name = 'Sale'  # type: ignore

    id = Column(Integer, primary_key=True)
    product_id = Column(ForeignKey('product.id'), nullable=False)
    date_sold = Column(Date)
    quantity_sold = Column(Integer, nullable=False)

    # parent relationships (access parent)
    product : Mapped["Product"] = relationship(back_populates=("SaleList"))

    # child relationships (access children)



class Stock(Base):  # type: ignore
    """
    description: Represents the quantity of each product available in stock.
    """
    __tablename__ = 'stock'
    _s_collection_name = 'Stock'  # type: ignore

    id = Column(Integer, primary_key=True)
    product_id = Column(ForeignKey('product.id'), nullable=False)
    quantity = Column(Integer, nullable=False)

    # parent relationships (access parent)
    product : Mapped["Product"] = relationship(back_populates=("StockList"))

    # child relationships (access children)



class Stocktransaction(Base):  # type: ignore
    """
    description: Records all transactions involving stock increases and decreases.
    """
    __tablename__ = 'stocktransaction'
    _s_collection_name = 'Stocktransaction'  # type: ignore

    id = Column(Integer, primary_key=True)
    product_id = Column(ForeignKey('product.id'), nullable=False)
    transaction_type = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    transaction_date = Column(Date)

    # parent relationships (access parent)
    product : Mapped["Product"] = relationship(back_populates=("StocktransactionList"))

    # child relationships (access children)
