"""
Graph service for Neo4j operations including shortest path queries.
"""

from typing import Dict, Any, List, Optional
from graph.neo4j_connection import get_neo4j


class GraphService:
    """Service for graph database operations."""
    
    def __init__(self):
        self.neo4j = get_neo4j()
    
    def find_shortest_path(self, source: str, destination: str) -> Dict[str, Any]:
        """
        Find shortest path between two nodes using Neo4j.
        
        Args:
            source: Source node name
            destination: Destination node name
        
        Returns:
            Dictionary with best_route, distance, and estimated_eta
        """
        if not self.neo4j.verify_connection():
            # Fallback to dummy data if Neo4j is unavailable
            return self._get_fallback_route(source, destination)
        
        try:
            # Cypher query for shortest path
            query = """
            MATCH (source:Node {name: $source}), (dest:Node {name: $destination})
            MATCH path = shortestPath((source)-[:CONNECTED_TO|DELIVERS_TO*]-(dest))
            REDUCE(total_distance = 0, r IN relationships(path) | total_distance + r.distance) AS distance
            RETURN path, distance
            LIMIT 1
            """
            
            result = self.neo4j.execute_query(query, {"source": source, "destination": destination})
            
            if result:
                path_data = result[0]
                path = path_data["path"]
                distance = path_data["distance"]
                
                # Extract node names from path
                route = [node["name"] for node in path.nodes]
                
                # Calculate ETA based on distance (assuming 60 km/h average speed)
                estimated_eta = distance / 60
                
                return {
                    "best_route": route,
                    "distance": distance,
                    "estimated_eta": round(estimated_eta, 1)
                }
            else:
                # No path found, return fallback
                return self._get_fallback_route(source, destination)
                
        except Exception as e:
            print(f"Error finding shortest path: {e}")
            return self._get_fallback_route(source, destination)
    
    def _get_fallback_route(self, source: str, destination: str) -> Dict[str, Any]:
        """
        Fallback route calculation when Neo4j is unavailable.
        Uses predefined routes for common city pairs.
        """
        # Predefined routes for common city pairs (Lucknow -> Varanasi example)
        fallback_routes = {
            ("Lucknow", "Varanasi"): {
                "best_route": ["Lucknow", "Prayagraj", "Varanasi"],
                "distance": 320,
                "estimated_eta": 5.3
            },
            ("Varanasi", "Lucknow"): {
                "best_route": ["Varanasi", "Prayagraj", "Lucknow"],
                "distance": 320,
                "estimated_eta": 5.3
            },
            ("Lucknow", "Patna"): {
                "best_route": ["Lucknow", "Prayagraj", "Varanasi", "Patna"],
                "distance": 450,
                "estimated_eta": 7.5
            },
            ("Patna", "Lucknow"): {
                "best_route": ["Patna", "Varanasi", "Prayagraj", "Lucknow"],
                "distance": 450,
                "estimated_eta": 7.5
            }
        }
        
        # Check if we have a predefined route
        route_key = (source, destination)
        if route_key in fallback_routes:
            return fallback_routes[route_key]
        
        # Generate a simple fallback route
        return {
            "best_route": [source, destination],
            "distance": 200,
            "estimated_eta": 3.3
        }
    
    def get_warehouse_network(self) -> Dict[str, Any]:
        """
        Get complete warehouse network graph.
        
        Returns:
            Dictionary with nodes and edges
        """
        if not self.neo4j.verify_connection():
            # Return dummy data if Neo4j is unavailable
            return self._get_fallback_network()
        
        try:
            # Query all nodes and relationships
            query = """
            MATCH (n)-[r]->(m)
            RETURN n as source, r as relationship, m as target
            """
            
            results = self.neo4j.execute_query(query)
            
            nodes = []
            edges = []
            seen_nodes = set()
            
            for record in results:
                source = record["source"]
                target = record["target"]
                rel = record["relationship"]
                
                # Add source node if not seen
                source_id = source.element_id
                if source_id not in seen_nodes:
                    nodes.append({
                        "id": str(source_id),
                        "type": list(source.labels)[0] if source.labels else "unknown",
                        "name": source.get("name", "Unknown"),
                        "location": {
                            "latitude": source.get("latitude", 0),
                            "longitude": source.get("longitude", 0)
                        },
                        "capacity": source.get("capacity", 0),
                        "utilization": source.get("utilization", 0)
                    })
                    seen_nodes.add(source_id)
                
                # Add target node if not seen
                target_id = target.element_id
                if target_id not in seen_nodes:
                    nodes.append({
                        "id": str(target_id),
                        "type": list(target.labels)[0] if target.labels else "unknown",
                        "name": target.get("name", "Unknown"),
                        "location": {
                            "latitude": target.get("latitude", 0),
                            "longitude": target.get("longitude", 0)
                        },
                        "capacity": target.get("capacity", 0),
                        "utilization": target.get("utilization", 0)
                    })
                    seen_nodes.add(target_id)
                
                # Add edge
                edges.append({
                    "id": str(rel.element_id),
                    "source": str(source_id),
                    "target": str(target_id),
                    "distance": rel.get("distance", 0),
                    "estimatedTime": rel.get("estimatedTime", 0),
                    "status": rel.get("status", "active"),
                    "type": rel.type
                })
            
            return {"nodes": nodes, "edges": edges}
            
        except Exception as e:
            print(f"Error getting warehouse network: {e}")
            return self._get_fallback_network()
    
    def _get_fallback_network(self) -> Dict[str, Any]:
        """Fallback warehouse network data when Neo4j is unavailable."""
        return {
            "nodes": [
                {
                    "id": "lucknow",
                    "type": "Warehouse",
                    "name": "Lucknow Warehouse",
                    "location": {"latitude": 26.8467, "longitude": 80.9462},
                    "capacity": 50000,
                    "utilization": 0.72
                },
                {
                    "id": "varanasi",
                    "type": "Hub",
                    "name": "Varanasi Hub",
                    "location": {"latitude": 25.3176, "longitude": 82.9739},
                    "capacity": 25000,
                    "utilization": 0.65
                },
                {
                    "id": "prayagraj",
                    "type": "Hub",
                    "name": "Prayagraj Hub",
                    "location": {"latitude": 25.4358, "longitude": 81.8463},
                    "capacity": 20000,
                    "utilization": 0.58
                },
                {
                    "id": "patna",
                    "type": "CustomerZone",
                    "name": "Patna Zone",
                    "location": {"latitude": 25.5941, "longitude": 85.1376},
                    "capacity": 15000,
                    "utilization": 0.45
                }
            ],
            "edges": [
                {
                    "id": "route-1",
                    "source": "lucknow",
                    "target": "prayagraj",
                    "distance": 120,
                    "estimatedTime": 2,
                    "status": "active",
                    "type": "CONNECTED_TO"
                },
                {
                    "id": "route-2",
                    "source": "prayagraj",
                    "target": "varanasi",
                    "distance": 120,
                    "estimatedTime": 2,
                    "status": "active",
                    "type": "CONNECTED_TO"
                },
                {
                    "id": "route-3",
                    "source": "varanasi",
                    "target": "patna",
                    "distance": 130,
                    "estimatedTime": 2.2,
                    "status": "active",
                    "type": "DELIVERS_TO"
                }
            ]
        }


# Global service instance
graph_service = GraphService()


def get_graph_service() -> GraphService:
    """Get the global graph service instance."""
    return graph_service
