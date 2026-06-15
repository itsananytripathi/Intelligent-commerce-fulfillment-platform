"""
Seed data for Neo4j graph database.
Creates warehouse network with nodes and relationships.
"""

from graph.neo4j_connection import get_neo4j, clear_graph


def seed_warehouse_network():
    """Seed the Neo4j graph with realistic Indian warehouse network data."""
    neo4j = get_neo4j()
    
    if not neo4j.verify_connection():
        print("Neo4j connection not available. Skipping graph seeding.")
        return
    
    try:
        # Clear existing graph
        print("Clearing existing graph...")
        clear_graph()
        
        # Create nodes
        print("Creating nodes...")
        
        # Warehouses (10 warehouses across major Indian cities)
        warehouses = [
            {
                "name": "Delhi Central Warehouse",
                "type": "Warehouse",
                "latitude": 28.7041,
                "longitude": 77.1025,
                "capacity": 60000,
                "utilization": 0.78
            },
            {
                "name": "Mumbai West Coast Warehouse",
                "type": "Warehouse",
                "latitude": 19.0760,
                "longitude": 72.8777,
                "capacity": 55000,
                "utilization": 0.82
            },
            {
                "name": "Bangalore Tech Warehouse",
                "type": "Warehouse",
                "latitude": 12.9716,
                "longitude": 77.5946,
                "capacity": 50000,
                "utilization": 0.75
            },
            {
                "name": "Hyderabad Cyber Warehouse",
                "type": "Warehouse",
                "latitude": 17.3850,
                "longitude": 78.4867,
                "capacity": 45000,
                "utilization": 0.71
            },
            {
                "name": "Chennai Port Warehouse",
                "type": "Warehouse",
                "latitude": 13.0827,
                "longitude": 80.2707,
                "capacity": 48000,
                "utilization": 0.68
            },
            {
                "name": "Pune Industrial Warehouse",
                "type": "Warehouse",
                "latitude": 18.5204,
                "longitude": 73.8567,
                "capacity": 42000,
                "utilization": 0.65
            },
            {
                "name": "Kolkata East Warehouse",
                "type": "Warehouse",
                "latitude": 22.5726,
                "longitude": 88.3639,
                "capacity": 40000,
                "utilization": 0.72
            },
            {
                "name": "Lucknow North Warehouse",
                "type": "Warehouse",
                "latitude": 26.8467,
                "longitude": 80.9462,
                "capacity": 35000,
                "utilization": 0.58
            },
            {
                "name": "Varanasi Heritage Warehouse",
                "type": "Warehouse",
                "latitude": 25.3176,
                "longitude": 82.9739,
                "capacity": 30000,
                "utilization": 0.52
            },
            {
                "name": "Patna Bihar Warehouse",
                "type": "Warehouse",
                "latitude": 25.5941,
                "longitude": 85.1376,
                "capacity": 28000,
                "utilization": 0.48
            }
        ]
        
        # Hubs (20 hubs connecting warehouses and customer zones)
        hubs = [
            {
                "name": "Noida Hub",
                "type": "Hub",
                "latitude": 28.5355,
                "longitude": 77.3910,
                "capacity": 25000,
                "utilization": 0.65
            },
            {
                "name": "Gurgaon Hub",
                "type": "Hub",
                "latitude": 28.4595,
                "longitude": 77.0266,
                "capacity": 23000,
                "utilization": 0.62
            },
            {
                "name": "Thane Hub",
                "type": "Hub",
                "latitude": 19.2183,
                "longitude": 72.9781,
                "capacity": 22000,
                "utilization": 0.68
            },
            {
                "name": "Navi Mumbai Hub",
                "type": "Hub",
                "latitude": 19.0330,
                "longitude": 73.0297,
                "capacity": 20000,
                "utilization": 0.59
            },
            {
                "name": "Electronic City Hub",
                "type": "Hub",
                "latitude": 12.8399,
                "longitude": 77.6770,
                "capacity": 18000,
                "utilization": 0.71
            },
            {
                "name": "Whitefield Hub",
                "type": "Hub",
                "latitude": 12.9698,
                "longitude": 77.7500,
                "capacity": 17000,
                "utilization": 0.67
            },
            {
                "name": "Madhapur Hub",
                "type": "Hub",
                "latitude": 17.4486,
                "longitude": 78.3915,
                "capacity": 16000,
                "utilization": 0.64
            },
            {
                "name": "Gachibowli Hub",
                "type": "Hub",
                "latitude": 17.4475,
                "longitude": 78.3759,
                "capacity": 15000,
                "utilization": 0.61
            },
            {
                "name": "Tambaram Hub",
                "type": "Hub",
                "latitude": 12.9252,
                "longitude": 80.1269,
                "capacity": 14000,
                "utilization": 0.58
            },
            {
                "name": "Perungudi Hub",
                "type": "Hub",
                "latitude": 12.9700,
                "longitude": 80.2200,
                "capacity": 13000,
                "utilization": 0.55
            },
            {
                "name": "Hinjawadi Hub",
                "type": "Hub",
                "latitude": 18.5679,
                "longitude": 73.7367,
                "capacity": 12000,
                "utilization": 0.52
            },
            {
                "name": "Kharadi Hub",
                "type": "Hub",
                "latitude": 18.5530,
                "longitude": 73.9379,
                "capacity": 11000,
                "utilization": 0.49
            },
            {
                "name": "Salt Lake Hub",
                "type": "Hub",
                "latitude": 22.5757,
                "longitude": 88.4281,
                "capacity": 10000,
                "utilization": 0.56
            },
            {
                "name": "Howrah Hub",
                "type": "Hub",
                "latitude": 22.5958,
                "longitude": 88.3436,
                "capacity": 9500,
                "utilization": 0.53
            },
            {
                "name": "Kanpur Hub",
                "type": "Hub",
                "latitude": 26.4499,
                "longitude": 80.3319,
                "capacity": 9000,
                "utilization": 0.47
            },
            {
                "name": "Prayagraj Hub",
                "type": "Hub",
                "latitude": 25.4358,
                "longitude": 81.8463,
                "capacity": 8500,
                "utilization": 0.44
            },
            {
                "name": "Mirzapur Hub",
                "type": "Hub",
                "latitude": 25.1337,
                "longitude": 82.5833,
                "capacity": 8000,
                "utilization": 0.41
            },
            {
                "name": "Gaya Hub",
                "type": "Hub",
                "latitude": 24.7914,
                "longitude": 85.0002,
                "capacity": 7500,
                "utilization": 0.38
            },
            {
                "name": "Muzaffarpur Hub",
                "type": "Hub",
                "latitude": 26.1196,
                "longitude": 85.3900,
                "capacity": 7000,
                "utilization": 0.35
            },
            {
                "name": "Bhagalpur Hub",
                "type": "Hub",
                "latitude": 25.2484,
                "longitude": 86.9818,
                "capacity": 6500,
                "utilization": 0.32
            }
        ]
        
        # Customer Zones (30 zones across India)
        customer_zones = [
            {
                "name": "South Delhi Zone",
                "type": "CustomerZone",
                "latitude": 28.5244,
                "longitude": 77.1855,
                "capacity": 12000,
                "utilization": 0.45
            },
            {
                "name": "North Delhi Zone",
                "type": "CustomerZone",
                "latitude": 28.7041,
                "longitude": 77.1025,
                "capacity": 11500,
                "utilization": 0.42
            },
            {
                "name": "Andheri Zone",
                "type": "CustomerZone",
                "latitude": 19.1196,
                "longitude": 72.8465,
                "capacity": 11000,
                "utilization": 0.48
            },
            {
                "name": "Bandra Zone",
                "type": "CustomerZone",
                "latitude": 19.0597,
                "longitude": 72.8295,
                "capacity": 10500,
                "utilization": 0.45
            },
            {
                "name": "Indiranagar Zone",
                "type": "CustomerZone",
                "latitude": 12.9784,
                "longitude": 77.6408,
                "capacity": 10000,
                "utilization": 0.52
            },
            {
                "name": "Koramangala Zone",
                "type": "CustomerZone",
                "latitude": 12.9352,
                "longitude": 77.6245,
                "capacity": 9500,
                "utilization": 0.49
            },
            {
                "name": "Banjara Hills Zone",
                "type": "CustomerZone",
                "latitude": 17.4316,
                "longitude": 78.4071,
                "capacity": 9000,
                "utilization": 0.46
            },
            {
                "name": "Jubilee Hills Zone",
                "type": "CustomerZone",
                "latitude": 17.4326,
                "longitude": 78.4071,
                "capacity": 8500,
                "utilization": 0.43
            },
            {
                "name": "Adyar Zone",
                "type": "CustomerZone",
                "latitude": 13.0067,
                "longitude": 80.2574,
                "capacity": 8000,
                "utilization": 0.40
            },
            {
                "name": "T Nagar Zone",
                "type": "CustomerZone",
                "latitude": 13.0417,
                "longitude": 80.2338,
                "capacity": 7500,
                "utilization": 0.37
            },
            {
                "name": "Koregaon Park Zone",
                "type": "CustomerZone",
                "latitude": 18.5314,
                "longitude": 73.8965,
                "capacity": 7000,
                "utilization": 0.44
            },
            {
                "name": "Viman Nagar Zone",
                "type": "CustomerZone",
                "latitude": 18.5636,
                "longitude": 73.9145,
                "capacity": 6500,
                "utilization": 0.41
            },
            {
                "name": "Park Street Zone",
                "type": "CustomerZone",
                "latitude": 22.5615,
                "longitude": 88.3629,
                "capacity": 6000,
                "utilization": 0.38
            },
            {
                "name": "Dum Dum Zone",
                "type": "CustomerZone",
                "latitude": 22.6167,
                "longitude": 88.3963,
                "capacity": 5500,
                "utilization": 0.35
            },
            {
                "name": "Alambagh Zone",
                "type": "CustomerZone",
                "latitude": 26.8467,
                "longitude": 80.9462,
                "capacity": 5000,
                "utilization": 0.42
            },
            {
                "name": "Gomti Nagar Zone",
                "type": "CustomerZone",
                "latitude": 26.8767,
                "longitude": 81.0167,
                "capacity": 4800,
                "utilization": 0.39
            },
            {
                "name": "Cantt Zone",
                "type": "CustomerZone",
                "latitude": 25.2814,
                "longitude": 82.9866,
                "capacity": 4500,
                "utilization": 0.36
            },
            {
                "name": "Lanka Zone",
                "type": "CustomerZone",
                "latitude": 25.4579,
                "longitude": 82.9859,
                "capacity": 4200,
                "utilization": 0.33
            },
            {
                "name": "Kankarbagh Zone",
                "type": "CustomerZone",
                "latitude": 25.6083,
                "longitude": 85.1346,
                "capacity": 4000,
                "utilization": 0.40
            },
            {
                "name": "Gandhi Maidan Zone",
                "type": "CustomerZone",
                "latitude": 25.6127,
                "longitude": 85.1444,
                "capacity": 3800,
                "utilization": 0.37
            },
            {
                "name": "Connaught Place Zone",
                "type": "CustomerZone",
                "latitude": 28.6313,
                "longitude": 77.2167,
                "capacity": 3600,
                "utilization": 0.34
            },
            {
                "name": "Saket Zone",
                "type": "CustomerZone",
                "latitude": 28.5254,
                "longitude": 77.2068,
                "capacity": 3400,
                "utilization": 0.31
            },
            {
                "name": "Powai Zone",
                "type": "CustomerZone",
                "latitude": 19.1197,
                "longitude": 72.9086,
                "capacity": 3200,
                "utilization": 0.38
            },
            {
                "name": "Malad Zone",
                "type": "CustomerZone",
                "latitude": 19.1865,
                "longitude": 72.8495,
                "capacity": 3000,
                "utilization": 0.35
            },
            {
                "name": "HSR Layout Zone",
                "type": "CustomerZone",
                "latitude": 12.9116,
                "longitude": 77.6371,
                "capacity": 2800,
                "utilization": 0.32
            },
            {
                "name": "JP Nagar Zone",
                "type": "CustomerZone",
                "latitude": 12.9105,
                "longitude": 77.5836,
                "capacity": 2600,
                "utilization": 0.29
            },
            {
                "name": "Secunderabad Zone",
                "type": "CustomerZone",
                "latitude": 17.4406,
                "longitude": 78.4967,
                "capacity": 2400,
                "utilization": 0.36
            },
            {
                "name": "Miyapur Zone",
                "type": "CustomerZone",
                "latitude": 17.4987,
                "longitude": 78.3565,
                "capacity": 2200,
                "utilization": 0.33
            },
            {
                "name": "Anna Nagar Zone",
                "type": "CustomerZone",
                "latitude": 13.0891,
                "longitude": 80.2097,
                "capacity": 2000,
                "utilization": 0.30
            },
            {
                "name": "Velachery Zone",
                "type": "CustomerZone",
                "latitude": 12.9815,
                "longitude": 80.2182,
                "capacity": 1800,
                "utilization": 0.27
            }
        ]
        
        # Create warehouse nodes
        for warehouse in warehouses:
            query = """
            CREATE (n:Node:Warehouse {
                name: $name,
                type: $type,
                latitude: $latitude,
                longitude: $longitude,
                capacity: $capacity,
                utilization: $utilization
            })
            """
            neo4j.execute_write(query, warehouse)
        
        # Create hub nodes
        for hub in hubs:
            query = """
            CREATE (n:Node:Hub {
                name: $name,
                type: $type,
                latitude: $latitude,
                longitude: $longitude,
                capacity: $capacity,
                utilization: $utilization
            })
            """
            neo4j.execute_write(query, hub)
        
        # Create customer zone nodes
        for zone in customer_zones:
            query = """
            CREATE (n:Node:CustomerZone {
                name: $name,
                type: $type,
                latitude: $latitude,
                longitude: $longitude,
                capacity: $capacity,
                utilization: $utilization
            })
            """
            neo4j.execute_write(query, zone)
        
        print(f"Created {len(warehouses)} warehouses, {len(hubs)} hubs, {len(customer_zones)} customer zones")
        
        # Create relationships
        print("Creating relationships...")
        
        relationships = [
            # Delhi Warehouse connections
            {
                "source": "Delhi Central Warehouse",
                "target": "Noida Hub",
                "type": "CONNECTED_TO",
                "distance": 25,
                "estimatedTime": 0.5,
                "status": "active"
            },
            {
                "source": "Delhi Central Warehouse",
                "target": "Gurgaon Hub",
                "type": "CONNECTED_TO",
                "distance": 30,
                "estimatedTime": 0.6,
                "status": "active"
            },
            # Mumbai Warehouse connections
            {
                "source": "Mumbai West Coast Warehouse",
                "target": "Thane Hub",
                "type": "CONNECTED_TO",
                "distance": 20,
                "estimatedTime": 0.4,
                "status": "active"
            },
            {
                "source": "Mumbai West Coast Warehouse",
                "target": "Navi Mumbai Hub",
                "type": "CONNECTED_TO",
                "distance": 25,
                "estimatedTime": 0.5,
                "status": "active"
            },
            # Bangalore Warehouse connections
            {
                "source": "Bangalore Tech Warehouse",
                "target": "Electronic City Hub",
                "type": "CONNECTED_TO",
                "distance": 15,
                "estimatedTime": 0.3,
                "status": "active"
            },
            {
                "source": "Bangalore Tech Warehouse",
                "target": "Whitefield Hub",
                "type": "CONNECTED_TO",
                "distance": 20,
                "estimatedTime": 0.4,
                "status": "active"
            },
            # Hyderabad Warehouse connections
            {
                "source": "Hyderabad Cyber Warehouse",
                "target": "Madhapur Hub",
                "type": "CONNECTED_TO",
                "distance": 10,
                "estimatedTime": 0.2,
                "status": "active"
            },
            {
                "source": "Hyderabad Cyber Warehouse",
                "target": "Gachibowli Hub",
                "type": "CONNECTED_TO",
                "distance": 12,
                "estimatedTime": 0.25,
                "status": "active"
            },
            # Chennai Warehouse connections
            {
                "source": "Chennai Port Warehouse",
                "target": "Tambaram Hub",
                "type": "CONNECTED_TO",
                "distance": 25,
                "estimatedTime": 0.5,
                "status": "active"
            },
            {
                "source": "Chennai Port Warehouse",
                "target": "Perungudi Hub",
                "type": "CONNECTED_TO",
                "distance": 20,
                "estimatedTime": 0.4,
                "status": "active"
            },
            # Pune Warehouse connections
            {
                "source": "Pune Industrial Warehouse",
                "target": "Hinjawadi Hub",
                "type": "CONNECTED_TO",
                "distance": 15,
                "estimatedTime": 0.3,
                "status": "active"
            },
            {
                "source": "Pune Industrial Warehouse",
                "target": "Kharadi Hub",
                "type": "CONNECTED_TO",
                "distance": 18,
                "estimatedTime": 0.35,
                "status": "active"
            },
            # Kolkata Warehouse connections
            {
                "source": "Kolkata East Warehouse",
                "target": "Salt Lake Hub",
                "type": "CONNECTED_TO",
                "distance": 12,
                "estimatedTime": 0.25,
                "status": "active"
            },
            {
                "source": "Kolkata East Warehouse",
                "target": "Howrah Hub",
                "type": "CONNECTED_TO",
                "distance": 15,
                "estimatedTime": 0.3,
                "status": "active"
            },
            # Lucknow Warehouse connections
            {
                "source": "Lucknow North Warehouse",
                "target": "Kanpur Hub",
                "type": "CONNECTED_TO",
                "distance": 80,
                "estimatedTime": 1.5,
                "status": "active"
            },
            {
                "source": "Lucknow North Warehouse",
                "target": "Prayagraj Hub",
                "type": "CONNECTED_TO",
                "distance": 120,
                "estimatedTime": 2.0,
                "status": "active"
            },
            # Varanasi Warehouse connections
            {
                "source": "Varanasi Heritage Warehouse",
                "target": "Prayagraj Hub",
                "type": "CONNECTED_TO",
                "distance": 120,
                "estimatedTime": 2.0,
                "status": "active"
            },
            {
                "source": "Varanasi Heritage Warehouse",
                "target": "Mirzapur Hub",
                "type": "CONNECTED_TO",
                "distance": 60,
                "estimatedTime": 1.0,
                "status": "active"
            },
            # Patna Warehouse connections
            {
                "source": "Patna Bihar Warehouse",
                "target": "Gaya Hub",
                "type": "CONNECTED_TO",
                "distance": 100,
                "estimatedTime": 1.8,
                "status": "active"
            },
            {
                "source": "Patna Bihar Warehouse",
                "target": "Muzaffarpur Hub",
                "type": "CONNECTED_TO",
                "distance": 80,
                "estimatedTime": 1.5,
                "status": "active"
            },
            # Inter-hub connections
            {
                "source": "Noida Hub",
                "target": "Gurgaon Hub",
                "type": "CONNECTED_TO",
                "distance": 35,
                "estimatedTime": 0.7,
                "status": "active"
            },
            {
                "source": "Thane Hub",
                "target": "Navi Mumbai Hub",
                "type": "CONNECTED_TO",
                "distance": 30,
                "estimatedTime": 0.6,
                "status": "active"
            },
            {
                "source": "Electronic City Hub",
                "target": "Whitefield Hub",
                "type": "CONNECTED_TO",
                "distance": 25,
                "estimatedTime": 0.5,
                "status": "active"
            },
            {
                "source": "Madhapur Hub",
                "target": "Gachibowli Hub",
                "type": "CONNECTED_TO",
                "distance": 8,
                "estimatedTime": 0.15,
                "status": "active"
            },
            {
                "source": "Tambaram Hub",
                "target": "Perungudi Hub",
                "type": "CONNECTED_TO",
                "distance": 15,
                "estimatedTime": 0.3,
                "status": "active"
            },
            {
                "source": "Hinjawadi Hub",
                "target": "Kharadi Hub",
                "type": "CONNECTED_TO",
                "distance": 20,
                "estimatedTime": 0.4,
                "status": "active"
            },
            {
                "source": "Salt Lake Hub",
                "target": "Howrah Hub",
                "type": "CONNECTED_TO",
                "distance": 10,
                "estimatedTime": 0.2,
                "status": "active"
            },
            {
                "source": "Kanpur Hub",
                "target": "Prayagraj Hub",
                "type": "CONNECTED_TO",
                "distance": 200,
                "estimatedTime": 3.5,
                "status": "active"
            },
            {
                "source": "Prayagraj Hub",
                "target": "Mirzapur Hub",
                "type": "CONNECTED_TO",
                "distance": 60,
                "estimatedTime": 1.0,
                "status": "active"
            },
            {
                "source": "Gaya Hub",
                "target": "Muzaffarpur Hub",
                "type": "CONNECTED_TO",
                "distance": 120,
                "estimatedTime": 2.0,
                "status": "active"
            },
            {
                "source": "Muzaffarpur Hub",
                "target": "Bhagalpur Hub",
                "type": "CONNECTED_TO",
                "distance": 150,
                "estimatedTime": 2.5,
                "status": "active"
            },
            # Hub to Customer Zone deliveries (sample)
            {
                "source": "Noida Hub",
                "target": "South Delhi Zone",
                "type": "DELIVERS_TO",
                "distance": 15,
                "estimatedTime": 0.3,
                "status": "active"
            },
            {
                "source": "Gurgaon Hub",
                "target": "North Delhi Zone",
                "type": "DELIVERS_TO",
                "distance": 20,
                "estimatedTime": 0.4,
                "status": "active"
            },
            {
                "source": "Thane Hub",
                "target": "Andheri Zone",
                "type": "DELIVERS_TO",
                "distance": 10,
                "estimatedTime": 0.2,
                "status": "active"
            },
            {
                "source": "Navi Mumbai Hub",
                "target": "Bandra Zone",
                "type": "DELIVERS_TO",
                "distance": 15,
                "estimatedTime": 0.3,
                "status": "active"
            },
            {
                "source": "Electronic City Hub",
                "target": "Indiranagar Zone",
                "type": "DELIVERS_TO",
                "distance": 8,
                "estimatedTime": 0.15,
                "status": "active"
            },
            {
                "source": "Whitefield Hub",
                "target": "Koramangala Zone",
                "type": "DELIVERS_TO",
                "distance": 10,
                "estimatedTime": 0.2,
                "status": "active"
            },
            {
                "source": "Madhapur Hub",
                "target": "Banjara Hills Zone",
                "type": "DELIVERS_TO",
                "distance": 5,
                "estimatedTime": 0.1,
                "status": "active"
            },
            {
                "source": "Gachibowli Hub",
                "target": "Jubilee Hills Zone",
                "type": "DELIVERS_TO",
                "distance": 3,
                "estimatedTime": 0.08,
                "status": "active"
            },
            {
                "source": "Tambaram Hub",
                "target": "Adyar Zone",
                "type": "DELIVERS_TO",
                "distance": 12,
                "estimatedTime": 0.25,
                "status": "active"
            },
            {
                "source": "Perungudi Hub",
                "target": "T Nagar Zone",
                "type": "DELIVERS_TO",
                "distance": 15,
                "estimatedTime": 0.3,
                "status": "active"
            },
            {
                "source": "Hinjawadi Hub",
                "target": "Koregaon Park Zone",
                "type": "DELIVERS_TO",
                "distance": 12,
                "estimatedTime": 0.25,
                "status": "active"
            },
            {
                "source": "Kharadi Hub",
                "target": "Viman Nagar Zone",
                "type": "DELIVERS_TO",
                "distance": 8,
                "estimatedTime": 0.15,
                "status": "active"
            },
            {
                "source": "Salt Lake Hub",
                "target": "Park Street Zone",
                "type": "DELIVERS_TO",
                "distance": 8,
                "estimatedTime": 0.15,
                "status": "active"
            },
            {
                "source": "Howrah Hub",
                "target": "Dum Dum Zone",
                "type": "DELIVERS_TO",
                "distance": 10,
                "estimatedTime": 0.2,
                "status": "active"
            },
            {
                "source": "Kanpur Hub",
                "target": "Alambagh Zone",
                "type": "DELIVERS_TO",
                "distance": 75,
                "estimatedTime": 1.4,
                "status": "active"
            },
            {
                "source": "Prayagraj Hub",
                "target": "Gomti Nagar Zone",
                "type": "DELIVERS_TO",
                "distance": 115,
                "estimatedTime": 2.0,
                "status": "active"
            },
            {
                "source": "Mirzapur Hub",
                "target": "Cantt Zone",
                "type": "DELIVERS_TO",
                "distance": 55,
                "estimatedTime": 1.0,
                "status": "active"
            },
            {
                "source": "Mirzapur Hub",
                "target": "Lanka Zone",
                "type": "DELIVERS_TO",
                "distance": 65,
                "estimatedTime": 1.2,
                "status": "active"
            },
            {
                "source": "Gaya Hub",
                "target": "Kankarbagh Zone",
                "type": "DELIVERS_TO",
                "distance": 95,
                "estimatedTime": 1.7,
                "status": "active"
            },
            {
                "source": "Muzaffarpur Hub",
                "target": "Gandhi Maidan Zone",
                "type": "DELIVERS_TO",
                "distance": 75,
                "estimatedTime": 1.4,
                "status": "active"
            },
            # Additional hub-to-zone connections for coverage
            {
                "source": "Noida Hub",
                "target": "Connaught Place Zone",
                "type": "DELIVERS_TO",
                "distance": 18,
                "estimatedTime": 0.35,
                "status": "active"
            },
            {
                "source": "Gurgaon Hub",
                "target": "Saket Zone",
                "type": "DELIVERS_TO",
                "distance": 12,
                "estimatedTime": 0.25,
                "status": "active"
            },
            {
                "source": "Thane Hub",
                "target": "Powai Zone",
                "type": "DELIVERS_TO",
                "distance": 25,
                "estimatedTime": 0.5,
                "status": "active"
            },
            {
                "source": "Navi Mumbai Hub",
                "target": "Malad Zone",
                "type": "DELIVERS_TO",
                "distance": 30,
                "estimatedTime": 0.6,
                "status": "active"
            },
            {
                "source": "Electronic City Hub",
                "target": "HSR Layout Zone",
                "type": "DELIVERS_TO",
                "distance": 6,
                "estimatedTime": 0.12,
                "status": "active"
            },
            {
                "source": "Whitefield Hub",
                "target": "JP Nagar Zone",
                "type": "DELIVERS_TO",
                "distance": 8,
                "estimatedTime": 0.15,
                "status": "active"
            },
            {
                "source": "Madhapur Hub",
                "target": "Secunderabad Zone",
                "type": "DELIVERS_TO",
                "distance": 15,
                "estimatedTime": 0.3,
                "status": "active"
            },
            {
                "source": "Gachibowli Hub",
                "target": "Miyapur Zone",
                "type": "DELIVERS_TO",
                "distance": 12,
                "estimatedTime": 0.25,
                "status": "active"
            },
            {
                "source": "Tambaram Hub",
                "target": "Anna Nagar Zone",
                "type": "DELIVERS_TO",
                "distance": 18,
                "estimatedTime": 0.35,
                "status": "active"
            },
            {
                "source": "Perungudi Hub",
                "target": "Velachery Zone",
                "type": "DELIVERS_TO",
                "distance": 10,
                "estimatedTime": 0.2,
                "status": "active"
            }
        ]
        
        for rel in relationships:
            query = f"""
            MATCH (source:Node {{name: $source}})
            MATCH (target:Node {{name: $target}})
            CREATE (source)-[r:{rel['type']} {{
                distance: $distance,
                estimatedTime: $estimatedTime,
                status: $status
            }}]->(target)
            """
            neo4j.execute_write(query, rel)
        
        print(f"Created {len(relationships)} relationships")
        print("Graph seeding completed successfully!")
        
    except Exception as e:
        print(f"Error during graph seeding: {e}")


if __name__ == "__main__":
    seed_warehouse_network()
