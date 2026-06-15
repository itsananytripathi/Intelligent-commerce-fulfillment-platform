"""
Conversion Agent - Handles conversion optimization and recommendations.
"""

from typing import Dict, Any
from tools.conversion_tool import ConversionTool


class ConversionAgent:
    """Agent responsible for conversion optimization."""
    
    def __init__(self):
        self.conversion_tool = ConversionTool()
    
    async def process(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Process conversion-related requests."""
        action = request.get("action", "recommend")
        
        if action == "recommend":
            result = await self.conversion_tool.get_recommendations(request)
        elif action == "analyze":
            result = await self.conversion_tool.analyze_conversion(request)
        else:
            result = {"error": "Unknown conversion action"}
        
        return result
