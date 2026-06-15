"""
Supervisor Agent - Orchestrates all other agents in the system.
Intelligently routes user queries to appropriate specialized agents.
"""

from typing import Dict, Any
from agents.conversion_agent import ConversionAgent
from agents.fulfillment_agent import FulfillmentAgent
from agents.route_agent import RouteAgent
from agents.analytics_agent import AnalyticsAgent
from agents.guardrail_agent import GuardrailAgent


class SupervisorAgent:
    """Main supervisor that routes requests to appropriate agents based on query analysis."""
    
    def __init__(self):
        self.conversion_agent = ConversionAgent()
        self.fulfillment_agent = FulfillmentAgent()
        self.route_agent = RouteAgent()
        self.analytics_agent = AnalyticsAgent()
        self.guardrail_agent = GuardrailAgent()
        
        # Query classification patterns
        self.conversion_keywords = [
            'conversion', 'purchase', 'buy', 'probability', 'recommend', 'offer',
            'customer', 'segment', 'churn', 'retention', 'sales', 'marketing'
        ]
        
        self.fulfillment_keywords = [
            'eta', 'delivery', 'fulfillment', 'shipping', 'time', 'arrive',
            'estimate', 'route', 'optimize', 'logistics', 'transport'
        ]
        
        self.route_keywords = [
            'route', 'path', 'shortest', 'warehouse', 'hub', 'network',
            'graph', 'connection', 'optimal', 'distance', 'between'
        ]
        
        self.analytics_keywords = [
            'analytics', 'metrics', 'kpi', 'dashboard', 'report', 'statistics',
            'revenue', 'orders', 'performance', 'trend', 'utilization'
        ]
    
    def _classify_query(self, query: str) -> str:
        """
        Classify user query into appropriate agent category.
        
        Args:
            query: User's natural language query
        
        Returns:
            Agent type: 'conversion', 'fulfillment', 'route', or 'analytics'
        """
        query_lower = query.lower()
        
        # Count keyword matches for each category
        conversion_score = sum(1 for keyword in self.conversion_keywords if keyword in query_lower)
        fulfillment_score = sum(1 for keyword in self.fulfillment_keywords if keyword in query_lower)
        route_score = sum(1 for keyword in self.route_keywords if keyword in query_lower)
        analytics_score = sum(1 for keyword in self.analytics_keywords if keyword in query_lower)
        
        # Find the category with highest score
        scores = {
            'conversion': conversion_score,
            'fulfillment': fulfillment_score,
            'route': route_score,
            'analytics': analytics_score
        }
        
        max_score = max(scores.values())
        
        # If no clear match, default to analytics
        if max_score == 0:
            return 'analytics'
        
        # Return the category with highest score
        for category, score in scores.items():
            if score == max_score:
                return category
        
        return 'analytics'
    
    async def process(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process incoming request and route to appropriate agent.
        Intelligently classifies the query and routes to the best agent.
        
        Args:
            request: Dictionary containing 'query' or 'type' and relevant data
        
        Returns:
            Response from the appropriate agent
        """
        # First, check guardrails
        guardrail_result = await self.guardrail_agent.validate(request)
        if not guardrail_result["valid"]:
            return {
                "error": "Request failed guardrail validation",
                "details": guardrail_result,
                "agent_used": "guardrail"
            }
        
        # Determine which agent to use
        query = request.get("query", "")
        request_type = request.get("type")
        
        # If explicit type is provided, use it; otherwise classify the query
        if request_type:
            agent_type = request_type
        elif query:
            agent_type = self._classify_query(query)
        else:
            agent_type = "analytics"  # Default to analytics
        
        # Route to appropriate agent
        if agent_type == "conversion":
            result = await self.conversion_agent.process(request)
            result["agent_used"] = "conversion"
        elif agent_type == "fulfillment":
            result = await self.fulfillment_agent.process(request)
            result["agent_used"] = "fulfillment"
        elif agent_type == "route":
            result = await self.route_agent.process(request)
            result["agent_used"] = "route"
        elif agent_type == "analytics":
            result = await self.analytics_agent.process(request)
            result["agent_used"] = "analytics"
        else:
            result = {
                "error": f"Unknown request type: {agent_type}",
                "agent_used": "none"
            }
        
        return result
    
    def get_agent_status(self) -> Dict[str, Any]:
        """Get status of all agents."""
        return {
            "supervisor": {
                "status": "active",
                "agents_available": ["conversion", "fulfillment", "route", "analytics", "guardrail"]
            },
            "conversion_agent": self.conversion_agent.get_status(),
            "fulfillment_agent": self.fulfillment_agent.get_status(),
            "route_agent": self.route_agent.get_status(),
            "analytics_agent": self.analytics_agent.get_status(),
            "guardrail_agent": self.guardrail_agent.get_status()
        }
