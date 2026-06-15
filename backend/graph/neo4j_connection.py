"""
Neo4j connection management for ICFP graph database.
"""

import os
from typing import Optional, Dict, Any, List
from neo4j import GraphDatabase

# Neo4j configuration
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "password")


class Neo4jConnection:
    """Neo4j database connection manager."""
    
    def __init__(self):
        self.driver = None
        self.connect()
    
    def connect(self):
        """Establish connection to Neo4j database."""
        try:
            self.driver = GraphDatabase.driver(
                NEO4J_URI,
                auth=(NEO4J_USER, NEO4J_PASSWORD)
            )
            print("Neo4j connection successful!")
        except Exception as e:
            print(f"Neo4j connection failed: {e}")
            print("Make sure Neo4j is running and credentials are correct.")
    
    def close(self):
        """Close the Neo4j connection."""
        if self.driver:
            self.driver.close()
            print("Neo4j connection closed.")
    
    def verify_connection(self) -> bool:
        """Verify if the connection is active."""
        if not self.driver:
            return False
        try:
            self.driver.verify_connectivity()
            return True
        except Exception:
            return False
    
    def execute_query(self, query: str, parameters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Execute a Cypher query and return results."""
        if not self.verify_connection():
            raise Exception("Neo4j connection is not active")
        
        with self.driver.session() as session:
            result = session.run(query, parameters or {})
            return [record.data() for record in result]
    
    def execute_write(self, query: str, parameters: Dict[str, Any] = None) -> None:
        """Execute a write operation (CREATE, UPDATE, DELETE)."""
        if not self.verify_connection():
            raise Exception("Neo4j connection is not active")
        
        with self.driver.session() as session:
            session.run(query, parameters or {})


# Global connection instance
neo4j_connection = Neo4jConnection()


def get_neo4j() -> Neo4jConnection:
    """Get the global Neo4j connection instance."""
    return neo4j_connection


def clear_graph() -> None:
    """Clear all nodes and relationships from the graph."""
    query = "MATCH (n) DETACH DELETE n"
    neo4j_connection.execute_write(query)
    print("Graph cleared successfully.")


if __name__ == "__main__":
    # Test Neo4j connection
    try:
        conn = get_neo4j()
        if conn.verify_connection():
            print("Neo4j is ready to use!")
        else:
            print("Neo4j connection verification failed.")
    except Exception as e:
        print(f"Error: {e}")
