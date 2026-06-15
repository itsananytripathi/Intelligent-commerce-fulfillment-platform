"""
Route Agent - Handles routing and navigation optimization.
"""

from typing import Dict, Any
from tools.eta_tool import ETATool


class RouteAgent:
    """Agent responsible for route optimization."""
    
    def __init__(self):
        self.eta_tool = ETATool()
    
    async def process(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Process routing-related requests."""
        action = request.get("action", "optimize")
        
        if action == "optimize":
            result = await self.eta_tool.optimize_route(request)
        elif action == "calculate":
            result = await self.eta_tool.calculate_eta(request)
        else:
            result = {"error": "Unknown route action"}
        
        return result
