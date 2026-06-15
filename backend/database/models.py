"""
SQLAlchemy ORM models for the ICFP database.
"""

from typing import Optional, List
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship, Mapped
from sqlalchemy.sql.sqltypes import Numeric
from datetime import datetime
from database.postgres import Base


class Customer(Base):
    """Customer model for storing customer information."""
    __tablename__ = "customers"
    
    id: Mapped[str] = Column(String(50), primary_key=True, index=True)
    name: Mapped[str] = Column(String(200), nullable=False)
    segment: Mapped[str] = Column(String(50), nullable=False)  # High-Value, Mid-Tier, New, At-Risk
    city: Mapped[str] = Column(String(100), nullable=False)
    orders_count: Mapped[int] = Column(Integer, default=0)
    total_spend: Mapped[float] = Column(Numeric(10, 2), default=0.0)
    created_at: Mapped[datetime] = Column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship with orders
    orders: Mapped[List["Order"]] = relationship("Order", back_populates="customer", cascade="all, delete-orphan")


class Warehouse(Base):
    """Warehouse model for storing warehouse information."""
    __tablename__ = "warehouses"
    
    id: Mapped[str] = Column(String(50), primary_key=True, index=True)
    name: Mapped[str] = Column(String(200), nullable=False)
    city: Mapped[str] = Column(String(100), nullable=False)
    capacity: Mapped[int] = Column(Integer, nullable=False)  # Total capacity in units
    utilization: Mapped[float] = Column(Numeric(3, 2), default=0.0)  # Current utilization percentage (0-1)
    created_at: Mapped[datetime] = Column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship with orders
    orders: Mapped[List["Order"]] = relationship("Order", back_populates="warehouse", cascade="all, delete-orphan")


class Order(Base):
    """Order model for storing order information."""
    __tablename__ = "orders"
    
    id: Mapped[str] = Column(String(50), primary_key=True, index=True)
    customer_id: Mapped[str] = Column(String(50), ForeignKey("customers.id"), nullable=False)
    product: Mapped[str] = Column(String(200), nullable=False)
    price: Mapped[float] = Column(Numeric(10, 2), nullable=False)
    status: Mapped[str] = Column(String(50), nullable=False)  # pending, processing, shipped, delivered, cancelled
    warehouse_id: Mapped[Optional[str]] = Column(String(50), ForeignKey("warehouses.id"), nullable=True)
    delivery_eta: Mapped[Optional[float]] = Column(Numeric(5, 2), nullable=True)  # Estimated delivery time in hours
    created_at: Mapped[datetime] = Column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    customer: Mapped["Customer"] = relationship("Customer", back_populates="orders")
    warehouse: Mapped[Optional["Warehouse"]] = relationship("Warehouse", back_populates="orders")
