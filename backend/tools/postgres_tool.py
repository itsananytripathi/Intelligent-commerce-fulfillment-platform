"""
Postgres Tool - Tools for PostgreSQL database operations.
"""

from typing import Dict, Any, List

try:
    from database.postgres import get_db
    from database.models import Customer, Order, Warehouse
    PSYCOPG2_AVAILABLE = True
except ImportError:
    PSYCOPG2_AVAILABLE = False


class PostgresTool:
    """Tool for PostgreSQL database operations."""
    
    def __init__(self):
        self.db_available = PSYCOPG2_AVAILABLE
    
    async def get_customers(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Get customers from database."""
        if not self.db_available:
            # Return dummy data if database is not available
            return {
                "customers": [
                    {"id": "CUST-001", "name": "John Smith", "segment": "High-Value", "city": "New York", "orders_count": 15, "total_spend": 4500.00},
                    {"id": "CUST-002", "name": "Sarah Johnson", "segment": "High-Value", "city": "Los Angeles", "orders_count": 22, "total_spend": 6800.00},
                    {"id": "CUST-003", "name": "Michael Brown", "segment": "Mid-Tier", "city": "Chicago", "orders_count": 8, "total_spend": 1200.00}
                ],
                "total": 3
            }
        
        try:
            db = next(get_db())
            customers = db.query(Customer).all()
            
            customer_data = []
            for customer in customers:
                customer_data.append({
                    "id": customer.id,
                    "name": customer.name,
                    "segment": customer.segment,
                    "city": customer.city,
                    "orders_count": customer.orders_count,
                    "total_spend": customer.total_spend
                })
            
            return {
                "customers": customer_data,
                "total": len(customer_data)
            }
        except Exception as e:
            return {"error": str(e), "customers": [], "total": 0}
    
    async def get_orders(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Get orders from database."""
        if not self.db_available:
            # Return dummy data if database is not available
            return {
                "orders": [
                    {"id": "ORD-001", "customer_id": "CUST-001", "product": "Laptop Pro 15", "price": 1299.99, "status": "delivered", "warehouse_id": "WH-001", "delivery_eta": 2.5},
                    {"id": "ORD-002", "customer_id": "CUST-002", "product": "Wireless Headphones", "price": 299.99, "status": "shipped", "warehouse_id": "WH-002", "delivery_eta": 3.0}
                ],
                "total": 2
            }
        
        try:
            db = next(get_db())
            orders = db.query(Order).all()
            
            order_data = []
            for order in orders:
                order_data.append({
                    "id": order.id,
                    "customer_id": order.customer_id,
                    "product": order.product,
                    "price": order.price,
                    "status": order.status,
                    "warehouse_id": order.warehouse_id,
                    "delivery_eta": order.delivery_eta
                })
            
            return {
                "orders": order_data,
                "total": len(order_data)
            }
        except Exception as e:
            return {"error": str(e), "orders": [], "total": 0}
    
    async def generate_report(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Generate analytics report from PostgreSQL."""
        if not self.db_available:
            # Return dummy data if database is not available
            return {
                "report_type": request.get("report_type", "summary"),
                "data": {
                    "total_orders": 1000,
                    "revenue": 50000,
                    "avg_order_value": 50,
                    "total_customers": 150,
                    "active_warehouses": 4
                }
            }
        
        try:
            db = next(get_db())
            
            # Calculate metrics
            total_orders = db.query(Order).count()
            total_customers = db.query(Customer).count()
            total_warehouses = db.query(Warehouse).count()
            
            # Calculate revenue
            revenue = db.query(Order).filter(Order.status.in_(["delivered", "shipped"])).all()
            total_revenue = sum(order.price for order in revenue)
            
            avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
            
            return {
                "report_type": request.get("report_type", "summary"),
                "data": {
                    "total_orders": total_orders,
                    "revenue": total_revenue,
                    "avg_order_value": avg_order_value,
                    "total_customers": total_customers,
                    "active_warehouses": total_warehouses
                }
            }
        except Exception as e:
            return {
                "report_type": request.get("report_type", "summary"),
                "error": str(e),
                "data": {}
            }
    
    async def query(self, query: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Execute SQL query."""
        if not self.db_available:
            return {"results": [], "error": "Database not available"}
        
        try:
            db = next(get_db())
            result = db.execute(query, params or {})
            results = result.fetchall()
            
            return {"results": [dict(row) for row in results]}
        except Exception as e:
            return {"error": str(e), "results": []}
