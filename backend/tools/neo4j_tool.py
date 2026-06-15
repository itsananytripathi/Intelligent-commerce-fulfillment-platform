"""
Neo4j Tool - Tools for Neo4j graph database operations.
"""

from typing import Dict, Any, List

try:
    from database.neo4j import get_neo4j
    NEO4J_AVAILABLE = True
except ImportError:
    NEO4J_AVAILABLE = False


class Neo4jTool:
    """Tool for Neo4j graph database operations."""
    
    def __init__(self):
        self.neo4j = None
        if NEO4J_AVAILABLE:
            try:
                self.neo4j = get_neo4j()
            except Exception as e:
                print(f"Failed to initialize Neo4j connection: {e}")
    
    async def get_warehouse_network(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Get warehouse network graph."""
        if not self.neo4j or not self.neo4j.verify_connection():
            # Return dummy data if Neo4j is not available
            return {
                "nodes": [
                    {"id": "warehouse-1", "type": "warehouse", "name": "Central Warehouse", "location": {"latitude": 40.7128, "longitude": -74.006}, "capacity": 50000, "utilization": 0.72, "throughput": 850},
                    {"id": "warehouse-2", "type": "warehouse", "name": "West Coast Warehouse", "location": {"latitude": 37.7749, "longitude": -122.4194}, "capacity": 40000, "utilization": 0.65, "throughput": 620},
                    {"id": "hub-1", "type": "hub", "name": "Regional Hub A", "location": {"latitude": 41.8781, "longitude": -87.6298}, "capacity": 15000, "utilization": 0.58, "throughput": 280},
                    {"id": "hub-2", "type": "hub", "name": "Regional Hub B", "location": {"latitude": 33.749, "longitude": -84.388}, "capacity": 12000, "utilization": 0.71, "throughput": 240}
                ],
                "edges": [
                    {"id": "route-1", "source": "warehouse-1", "target": "hub-1", "distance": 450, "estimatedTime": 6, "status": "active"},
                    {"id": "route-2", "source": "warehouse-1", "target": "hub-2", "distance": 650, "estimatedTime": 9, "status": "active"},
                    {"id": "route-3", "source": "warehouse-2", "target": "hub-1", "distance": 1800, "estimatedTime": 24, "status": "active"}
                ]
            }
        
        try:
            # Query Neo4j for warehouse network
            query = """
            MATCH (n)-[r]->(m)
            RETURN n as source, r as relationship, m as target
            """
            results = self.neo4j.execute_query(query)
            
            # Transform results into node/edge format
            nodes = []
            edges = []
            
            for record in results:
                source = record.get("source")
                target = record.get("target")
                rel = record.get("relationship")
                
                # Add nodes if not already added
                if source and not any(n["id"] == source.element_id for n in nodes):
                    nodes.append({
                        "id": str(source.element_id),
                        "type": list(source.labels)[0] if source.labels else "unknown",
                        "name": source.get("name", "Unknown"),
                        "location": {"latitude": source.get("latitude", 0), "longitude": source.get("longitude", 0)},
                        "capacity": source.get("capacity", 0),
                        "utilization": source.get("utilization", 0),
                        "throughput": source.get("throughput", 0)
                    })
                
                if target and not any(n["id"] == target.element_id for n in nodes):
                    nodes.append({
                        "id": str(target.element_id),
                        "type": list(target.labels)[0] if target.labels else "unknown",
                        "name": target.get("name", "Unknown"),
                        "location": {"latitude": target.get("latitude", 0), "longitude": target.get("longitude", 0)},
                        "capacity": target.get("capacity", 0),
                        "utilization": target.get("utilization", 0),
                        "throughput": target.get("throughput", 0)
                    })
                
                # Add edge
                if rel:
                    edges.append({
                        "id": str(rel.element_id),
                        "source": str(source.element_id),
                        "target": str(target.element_id),
                        "distance": rel.get("distance", 0),
                        "estimatedTime": rel.get("estimatedTime", 0),
                        "status": rel.get("status", "active")
                    })
            
            return {"nodes": nodes, "edges": edges}
        except Exception as e:
            return {"error": str(e), "nodes": [], "edges": []}
    
    async def query_graph(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Query graph database."""
        if not self.neo4j or not self.neo4j.verify_connection():
            return {
                "nodes": [],
                "relationships": [],
                "query": request.get("query", ""),
                "error": "Neo4j not available"
            }
        
        try:
            query = request.get("query", "")
            parameters = request.get("parameters", {})
            results = self.neo4j.execute_query(query, parameters)
            
            return {
                "results": results,
                "query": query
            }
        except Exception as e:
            return {
                "error": str(e),
                "results": [],
                "query": query
            }
    
    async def create_relationship(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Create relationship in graph."""
        if not self.neo4j or not self.neo4j.verify_connection():
            return {"success": False, "error": "Neo4j not available"}
        
        try:
            source_id = request.get("source_id")
            target_id = request.get("target_id")
            relationship_type = request.get("relationship_type", "CONNECTED_TO")
            properties = request.get("properties", {})
            
            query = f"""
            MATCH (source), (target)
            WHERE elementId(source) = $source_id AND elementId(target) = $target_id
            CREATE (source)-[r:{relationship_type}]->(target)
            SET r += $properties
            RETURN r
            """
            
            self.neo4j.execute_write(query, {
                "source_id": source_id,
                "target_id": target_id,
                "properties": properties
            })
            
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}
