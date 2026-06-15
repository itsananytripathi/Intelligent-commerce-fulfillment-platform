"""
Seed data for the ICFP database.
Run this file to populate the database with sample data.
"""

from database.postgres import SessionLocal, init_db
from database.models import Customer, Warehouse, Order
import random


def seed_customers(db):
    """Seed customers table with realistic Indian data."""
    cities = ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai", "Pune", "Lucknow", "Varanasi", "Kolkata", "Patna"]
    segments = ["High-Value", "Mid-Tier", "New", "At-Risk"]
    first_names = ["Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Reyansh", "Ayaan", "Krishna", "Ishaan", 
                   "Shaurya", "Atharv", "Advik", "Pranav", "Advaith", "Aaryan", "Dhruv", "Kabir", "Ritvik", "Darsh",
                   "Saanvi", "Anya", "Aadhya", "Pari", "Diya", "Ananya", "Myra", "Aarohi", "Meera", "Riya",
                   "Ishita", "Kavya", "Sia", "Anika", "Vanya", "Navya", "Ahana", "Prisha", "Ridhima", "Sara"]
    last_names = ["Sharma", "Patel", "Singh", "Kumar", "Gupta", "Das", "Rao", "Reddy", "Nair", "Iyer",
                  "Verma", "Malhotra", "Kapoor", "Khanna", "Saxena", "Jain", "Agarwal", "Mehta", "Shah", "Desai"]
    
    customers = []
    for i in range(1, 51):
        customer = Customer(
            id=f"CUST-{i:03d}",
            name=f"{random.choice(first_names)} {random.choice(last_names)}",
            segment=random.choice(segments),
            city=random.choice(cities),
            orders_count=random.randint(1, 30),
            total_spend=random.uniform(100, 10000)
        )
        customers.append(customer)
    
    db.add_all(customers)
    db.commit()
    print(f"Seeded {len(customers)} customers")


def seed_warehouses(db):
    """Seed warehouses table with realistic Indian data."""
    cities = ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai", "Pune", "Lucknow", "Varanasi", "Kolkata", "Patna"]
    names = [
        "Delhi Central Warehouse", "Mumbai West Coast Warehouse", "Bangalore Tech Warehouse",
        "Hyderabad Cyber Warehouse", "Chennai Port Warehouse", "Pune Industrial Warehouse",
        "Lucknow North Warehouse", "Varanasi Heritage Warehouse", "Kolkata East Warehouse", "Patna Bihar Warehouse"
    ]
    
    warehouses = []
    for i in range(1, 11):
        warehouse = Warehouse(
            id=f"WH-{i:03d}",
            name=names[i-1],
            city=cities[i-1],
            capacity=random.randint(20000, 60000),
            utilization=random.uniform(0.4, 0.9)
        )
        warehouses.append(warehouse)
    
    db.add_all(warehouses)
    db.commit()
    print(f"Seeded {len(warehouses)} warehouses")


def seed_orders(db):
    """Seed orders table with realistic Indian e-commerce data."""
    products = [
        "Laptop Pro 15", "Wireless Headphones", "Smart Watch", "Tablet Air", 
        "Bluetooth Speaker", "Gaming Monitor", "Mechanical Keyboard", "Webcam HD",
        "External SSD 1TB", "USB-C Hub", "Wireless Mouse", "Ergonomic Chair",
        "Standing Desk", "Monitor Arm", "Cable Management Kit", "Laptop Stand",
        "Webcam Cover", "Screen Cleaner", "USB Hub", "Power Strip",
        "Smartphone 15 Pro", "Wireless Earbuds", "Power Bank 20000mAh", "Smart TV 55 inch",
        "Air Fryer", "Coffee Maker", "Blender", "Food Processor", "Iron Box", "Vacuum Cleaner"
    ]
    statuses = ["pending", "processing", "shipped", "delivered", "cancelled"]
    
    orders = []
    for i in range(1, 201):
        customer_id = f"CUST-{random.randint(1, 50):03d}"
        warehouse_id = f"WH-{random.randint(1, 10):03d}"
        
        order = Order(
            id=f"ORD-{i:03d}",
            customer_id=customer_id,
            product=random.choice(products),
            price=random.uniform(500, 150000),  # Realistic Indian pricing in INR
            status=random.choice(statuses),
            warehouse_id=warehouse_id if random.random() > 0.1 else None,
            delivery_eta=random.uniform(2, 72) if random.random() > 0.2 else None  # ETA in hours
        )
        orders.append(order)
    
    db.add_all(orders)
    db.commit()
    print(f"Seeded {len(orders)} orders")


def seed_all():
    """Seed all tables with sample data."""
    print("Starting database seeding...")
    
    # Initialize database tables
    init_db()
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Clear existing data
        print("Clearing existing data...")
        db.query(Order).delete()
        db.query(Customer).delete()
        db.query(Warehouse).delete()
        db.commit()
        
        # Seed data
        seed_warehouses(db)
        seed_customers(db)
        seed_orders(db)
        
        print("Database seeding completed successfully!")
        
    except Exception as e:
        print(f"Error during seeding: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_all()
