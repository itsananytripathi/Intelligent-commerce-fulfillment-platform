"""
Analytics schemas - Data models for analytics-related operations.
"""

from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class AnalyticsRequest(BaseModel):
    """Schema for analytics requests."""
    report_type: str
    date_range: Optional[dict] = None
    filters: Optional[Dict[str, Any]] = None


class AnalyticsReport(BaseModel):
    """Schema for analytics report."""
    report_type: str
    data: Dict[str, Any]
    generated_at: str
    period: str


class GraphQuery(BaseModel):
    """Schema for graph database queries."""
    query: str
    parameters: Optional[Dict[str, Any]] = None


class GraphResult(BaseModel):
    """Schema for graph query results."""
    nodes: List[Dict[str, Any]]
    relationships: List[Dict[str, Any]]
    query: str
