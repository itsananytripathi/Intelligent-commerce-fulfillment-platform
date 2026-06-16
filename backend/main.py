"""
Main entry point for the Intelligent Commerce & Fulfillment Platform (ICFP) backend.
"""

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agents.supervisor import SupervisorAgent
from models.conversion_model import get_conversion_model
from models.eta_model import get_eta_model

app = FastAPI(title="ICFP Backend API")

# Configure CORS
# Get frontend URL from environment variable or use localhost for development
frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        frontend_url,
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3001"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

supervisor = SupervisorAgent()
conversion_model = get_conversion_model()
eta_model = get_eta_model()

@app.get("/")
async def root():
    return {"message": "ICFP Backend API is running"}

@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "service": "ICFP Backend API",
        "version": "1.0.0"
    }

@app.post("/api/process")
async def process_request(request: dict):
    """Process incoming requests through the supervisor agent."""
    result = await supervisor.process(request)
    return result

@app.post("/predict-conversion")
async def predict_conversion(request: dict):
    """Predict conversion probability using XGBoost model."""
    try:
        # Extract features from request
        features = {
            "orders_count": request.get("orders_count", 0),
            "avg_order_value": request.get("avg_order_value", 0),
            "days_since_last_purchase": request.get("days_since_last_purchase", 0)
        }
        
        # Get prediction from model
        probability = conversion_model.predict(features)
        
        # Calculate risk score and determine segment
        risk_score = 1 - probability
        if probability >= 0.8:
            segment = "High-Value"
            action = "Send personalized offer"
        elif probability >= 0.5:
            segment = "Mid-Tier"
            action = "Send promotional discount"
        else:
            segment = "At-Risk"
            action = "Send re-engagement campaign"
        
        return {
            "purchase_probability": round(probability, 2),
            "risk_score": round(risk_score, 2),
            "customer_segment": segment,
            "recommended_action": action,
            "confidence": 0.85
        }
    except Exception as e:
        return {
            "error": str(e),
            "purchase_probability": 0.5,
            "risk_score": 0.5,
            "customer_segment": "Unknown",
            "recommended_action": "Review manually",
            "confidence": 0.0
        }

@app.post("/predict-eta")
async def predict_eta(request: dict):
    """Predict ETA using LightGBM model."""
    try:
        # Extract features from request
        features = {
            "distance": request.get("distance", 0),
            "traffic": request.get("traffic", "medium"),
            "weather": request.get("weather", "clear")
        }
        
        # Get prediction from model
        eta = eta_model.predict(features)
        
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

@app.get("/warehouse-network")
async def get_warehouse_network():
    """Get warehouse network with dummy response."""
    return {
        "nodes": [
            {
                "id": "warehouse-1",
                "type": "warehouse",
                "name": "Central Warehouse",
                "location": {"latitude": 40.7128, "longitude": -74.006},
                "capacity": 50000,
                "utilization": 0.72,
                "throughput": 850
            },
            {
                "id": "warehouse-2",
                "type": "warehouse",
                "name": "West Coast Warehouse",
                "location": {"latitude": 37.7749, "longitude": -122.4194},
                "capacity": 40000,
                "utilization": 0.65,
                "throughput": 620
            },
            {
                "id": "hub-1",
                "type": "hub",
                "name": "Regional Hub A",
                "location": {"latitude": 41.8781, "longitude": -87.6298},
                "capacity": 15000,
                "utilization": 0.58,
                "throughput": 280
            },
            {
                "id": "hub-2",
                "type": "hub",
                "name": "Regional Hub B",
                "location": {"latitude": 33.749, "longitude": -84.388},
                "capacity": 12000,
                "utilization": 0.71,
                "throughput": 240
            }
        ],
        "edges": [
            {
                "id": "route-1",
                "source": "warehouse-1",
                "target": "hub-1",
                "distance": 450,
                "estimatedTime": 6,
                "status": "active"
            },
            {
                "id": "route-2",
                "source": "warehouse-1",
                "target": "hub-2",
                "distance": 650,
                "estimatedTime": 9,
                "status": "active"
            },
            {
                "id": "route-3",
                "source": "warehouse-2",
                "target": "hub-1",
                "distance": 1800,
                "estimatedTime": 24,
                "status": "active"
            }
        ]
    }

@app.get("/agent-status")
async def get_agent_status():
    """Get health status of all agents."""
    try:
        # Check if supervisor is available
        supervisor_status = "active" if supervisor else "inactive"
        
        # Check ML models
        conversion_status = "active" if conversion_model else "inactive"
        eta_status = "active" if eta_model else "inactive"
        
        # Check database connections
        try:
            from database.postgres import get_db
            db = next(get_db())
            db.close()
            postgres_status = "active"
        except:
            postgres_status = "inactive"
        
        try:
            from database.neo4j import get_neo4j
            neo4j_conn = get_neo4j()
            neo4j_status = "active" if neo4j_conn.verify_connection() else "inactive"
        except:
            neo4j_status = "inactive"
        
        return {
            "supervisor": supervisor_status,
            "conversion": conversion_status,
            "fulfillment": eta_status,
            "analytics": postgres_status,
            "guardrail": "active"
        }
    except Exception as e:
        return {
            "supervisor": "error",
            "conversion": "error",
            "fulfillment": "error",
            "analytics": "error",
            "guardrail": "error",
            "error": str(e)
        }

@app.get("/dashboard-metrics")
async def get_dashboard_metrics():
    """Get dashboard metrics from PostgreSQL database."""
    try:
        from database.postgres import get_db
        from database.models import Customer, Order, Warehouse
        
        db = next(get_db())
        
        # Get total orders
        total_orders = db.query(Order).count()
        
        # Get active customers (customers with orders in last 30 days)
        active_customers = db.query(Customer).filter(Customer.orders_count > 0).count()
        
        # Calculate conversion rate (delivered orders / total orders)
        delivered_orders = db.query(Order).filter(Order.status == "delivered").count()
        conversion_rate = (delivered_orders / total_orders * 100) if total_orders > 0 else 0
        
        # Calculate average ETA
        orders_with_eta = db.query(Order).filter(Order.delivery_eta.isnot(None)).all()
        avg_eta = sum(order.delivery_eta for order in orders_with_eta) / len(orders_with_eta) if orders_with_eta else 0
        
        # Calculate total revenue
        all_orders = db.query(Order).all()
        total_revenue = sum(order.price for order in all_orders)
        
        # Calculate average warehouse utilization
        warehouses = db.query(Warehouse).all()
        avg_utilization = sum(w.utilization for w in warehouses) / len(warehouses) if warehouses else 0
        
        db.close()
        
        return {
            "total_orders": total_orders,
            "active_customers": active_customers,
            "conversion_rate": round(conversion_rate, 2),
            "avg_eta": round(avg_eta, 2),
            "total_revenue": round(total_revenue, 2),
            "avg_utilization": round(avg_utilization, 2)
        }
    except Exception as e:
        # Return fallback metrics if database is not available
        return {
            "total_orders": 200,
            "active_customers": 50,
            "conversion_rate": 75.0,
            "avg_eta": 18.5,
            "total_revenue": 150000.00,
            "avg_utilization": 0.68,
            "error": str(e)
        }

@app.get("/optimal-route")
async def get_optimal_route(source: str, destination: str):
    """Get optimal route between two locations using Neo4j shortest path."""
    try:
        from graph.graph_service import get_graph_service
        
        graph_service = get_graph_service()
        result = graph_service.find_shortest_path(source, destination)
        
        return result
    except Exception as e:
        # Return fallback route if graph service is unavailable
        return {
            "best_route": [source, destination],
            "distance": 200,
            "estimated_eta": 3.3,
            "error": str(e)
        }

@app.post("/supervisor")
async def supervisor_query(request: dict):
    """
    Process user query through Supervisor Agent for intelligent routing.
    Demonstrates multi-agent architecture.
    
    Request format:
    {
        "query": "What is the conversion rate for customer X?",
        "data": { ...optional data... }
    }
    
    Or explicit type:
    {
        "type": "conversion",
        "data": { ... }
    }
    """
    try:
        from agents.supervisor import SupervisorAgent
        
        supervisor = SupervisorAgent()
        result = await supervisor.process(request)
        
        return result
    except Exception as e:
        return {
            "error": f"Supervisor processing failed: {str(e)}",
            "agent_used": "none"
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
