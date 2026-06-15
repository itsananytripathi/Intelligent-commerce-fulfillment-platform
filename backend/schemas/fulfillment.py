"""
Fulfillment schemas - Data models for fulfillment-related operations.
"""

from pydantic import BaseModel
from typing import List, Optional


class FulfillmentRequest(BaseModel):
    """Schema for fulfillment requests."""
    order_id: str
    action: str = "estimate"
    origin: str
    destination: str
    items: List[dict]


class ETAResponse(BaseModel):
    """Schema for ETA response."""
    eta_minutes: int
    distance_km: float
    route: str
    confidence: float


class RouteOptimization(BaseModel):
    """Schema for route optimization results."""
    optimized_route: List[str]
    total_distance_km: float
    total_time_minutes: int
    stops: int
