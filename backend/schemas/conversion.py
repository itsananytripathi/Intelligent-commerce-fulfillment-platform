"""
Conversion schemas - Data models for conversion-related operations.
"""

from pydantic import BaseModel
from typing import List, Optional


class ConversionRequest(BaseModel):
    """Schema for conversion optimization requests."""
    user_id: str
    product_id: str
    action: str = "recommend"
    context: Optional[dict] = None


class ConversionRecommendation(BaseModel):
    """Schema for conversion recommendations."""
    recommendations: List[str]
    confidence_score: float
    expected_impact: str


class ConversionMetrics(BaseModel):
    """Schema for conversion metrics."""
    conversion_rate: float
    bounce_rate: float
    avg_session_duration: int
    total_visitors: int
    total_conversions: int
