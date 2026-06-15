"""
Analytics Agent - Handles data analytics and reporting.
"""

from typing import Dict, Any
from tools.postgres_tool import PostgresTool
from tools.neo4j_tool import Neo4jTool


class AnalyticsAgent:
    """Agent responsible for data analytics."""
    
    def __init__(self):
        self.postgres_tool = PostgresTool()
        self.neo4j_tool = Neo4jTool()
    
    async def process(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Process analytics-related requests."""
        action = request.get("action", "report")
        
        if action == "report":
            result = await self.postgres_tool.generate_report(request)
        elif action == "graph":
            result = await self.neo4j_tool.query_graph(request)
        else:
            result = {"error": "Unknown analytics action"}
        
        return result
