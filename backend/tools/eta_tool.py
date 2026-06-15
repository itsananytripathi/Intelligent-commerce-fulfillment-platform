"""
ETA Tool - Tools for ETA calculation and route optimization.
"""

from typing import Dict, Any
from models.eta_model import get_eta_model


class ETATool:
    """Tool for ETA and route optimization operations."""
    
    def __init__(self):
        self.model = get_eta_model()
    
    async def predict_eta(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Predict ETA using ML model."""
        try:
            features = {
                "distance": request.get("distance", 0),
                "traffic": request.get("traffic", "medium"),
                "weather": request.get("weather", "clear")
            }
            
            eta = self.model.predict(features)
            
            # Determine risk level based on ETA
            if eta <= 12:
                risk = "Low"
                confidence = 95
            elif eta <= 24:
                risk = "Medium"
                confidence = 85
            else:
                risk = "High"
                confidence = 75
            
            return {
                "eta_hours": round(eta, 1),
                "confidence": confidence,
                "risk": risk
            }
        except Exception as e:
            return {
                "error": str(e),
                "eta_hours": 24.0,
                "confidence": 50,
                "risk": "Unknown"
            }
    
    async def calculate_eta(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate estimated time of arrival."""
        origin = request.get("origin", "")
        destination = request.get("destination", "")
        distance = request.get("distance", 0)
        traffic = request.get("traffic", "medium")
        weather = request.get("weather", "clear")
        
        # Use the ML model prediction
        prediction = await self.predict_eta({
            "distance": distance,
            "traffic": traffic,
            "weather": weather
        })
        
        return {
            "eta_hours": prediction["eta_hours"],
            "eta_minutes": prediction["eta_hours"] * 60,
            "distance_km": distance,
            "route": "optimized",
            "confidence": prediction["confidence"],
            "risk": prediction["risk"]
        }
    
    async def optimize_route(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize delivery route."""
        locations = request.get("locations", [])
        
        # Simple route optimization - sort by distance (placeholder)
        # In production, this would use a proper routing algorithm
        optimized_route = locations if locations else []
        
        # Calculate total distance and time
        total_distance = sum(loc.get("distance", 0) for loc in optimized_route)
        total_time = total_distance / 60  # Assuming 60 km/h average speed
        
        return {
            "optimized_route": optimized_route,
            "total_distance_km": round(total_distance, 2),
            "total_time_hours": round(total_time, 2),
            "total_time_minutes": round(total_time * 60, 0)
        }
