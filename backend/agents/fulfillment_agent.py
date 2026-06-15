"""
Fulfillment Agent - Handles order fulfillment and logistics.
"""

from typing import Dict, Any
from tools.eta_tool import ETATool


class FulfillmentAgent:
    """Agent responsible for order fulfillment."""
    
    def __init__(self):
        self.eta_tool = ETATool()
    
    async def process(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Process fulfillment-related requests."""
        action = request.get("action", "estimate")
        
        if action == "estimate":
            result = await self.eta_tool.calculate_eta(request)
        elif action == "optimize":
            result = await self.eta_tool.optimize_route(request)
        else:
            result = {"error": "Unknown fulfillment action"}
        
        return result
