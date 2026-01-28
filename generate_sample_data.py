"""
Sample Data Generator for Personal PowerBI Dashboard
This script generates sample data and inserts it into MongoDB for testing
"""

from pymongo import MongoClient
from datetime import datetime, timedelta
import random
import json

# Sample data generators
def generate_sales_data(num_records=500):
    """Generate sample sales data"""
    products = ["Widget A", "Widget B", "Gadget X", "Gadget Y", "Tool Z"]
    regions = ["North", "South", "East", "West", "Central"]
    
    data = []
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        date = start_date + timedelta(days=random.randint(0, 365))
        quantity = random.randint(10, 500)
        price = random.uniform(10, 100)
        
        record = {
            "date": date.strftime("%Y-%m-%d"),
            "product": random.choice(products),
            "quantity": quantity,
            "price": round(price, 2),
            "revenue": round(quantity * price, 2),
            "region": random.choice(regions),
            "sales_rep": f"Rep_{random.randint(1, 20)}",
            "customer_type": random.choice(["New", "Returning", "VIP"])
        }
        data.append(record)
    
    return data

def generate_user_analytics(num_records=300):
    """Generate sample user analytics data"""
    countries = ["USA", "UK", "Canada", "Australia", "Germany", "France", "India", "Japan"]
    subscription_types = ["Free", "Basic", "Premium", "Enterprise"]
    
    data = []
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        signup_date = start_date + timedelta(days=random.randint(0, 365))
        
        record = {
            "user_id": f"USER_{i+1:05d}",
            "signup_date": signup_date.strftime("%Y-%m-%d"),
            "age": random.randint(18, 70),
            "country": random.choice(countries),
            "subscription_type": random.choice(subscription_types),
            "sessions": random.randint(1, 200),
            "total_time_minutes": random.randint(10, 5000),
            "devices_used": random.randint(1, 5),
            "is_active": random.choice([True, False])
        }
        data.append(record)
    
    return data

def generate_inventory_data(num_records=150):
    """Generate sample inventory data"""
    categories = ["Electronics", "Clothing", "Food", "Books", "Toys", "Furniture"]
    warehouses = ["Warehouse A", "Warehouse B", "Warehouse C", "Warehouse D"]
    
    data = []
    
    for i in range(num_records):
        stock_level = random.randint(0, 1000)
        reorder_point = random.randint(50, 200)
        
        record = {
            "item_id": f"SKU-{i+1:04d}",
            "item_name": f"Product {i+1}",
            "category": random.choice(categories),
            "stock_level": stock_level,
            "reorder_point": reorder_point,
            "unit_cost": round(random.uniform(5, 500), 2),
            "warehouse": random.choice(warehouses),
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "needs_reorder": stock_level < reorder_point
        }
        data.append(record)
    
    return data

def generate_employee_data(num_records=100):
    """Generate sample employee data"""
    departments = ["Sales", "Engineering", "Marketing", "HR", "Finance", "Operations"]
    positions = ["Manager", "Senior", "Junior", "Lead", "Associate"]
    
    data = []
    
    for i in range(num_records):
        hire_date = datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1460))
        
        record = {
            "employee_id": f"EMP_{i+1:04d}",
            "name": f"Employee {i+1}",
            "department": random.choice(departments),
            "position": random.choice(positions),
            "hire_date": hire_date.strftime("%Y-%m-%d"),
            "salary": random.randint(40000, 150000),
            "performance_score": round(random.uniform(1, 5), 1),
            "projects_completed": random.randint(0, 50),
            "is_remote": random.choice([True, False])
        }
        data.append(record)
    
    return data

def insert_sample_data(connection_string="mongodb://localhost:27017/"):
    """Insert all sample data into MongoDB"""
    try:
        # Connect to MongoDB
        client = MongoClient(connection_string)
        db = client['powerbi_sample_data']
        
        print("🔌 Connected to MongoDB")
        print("📊 Database: powerbi_sample_data")
        print()
        
        # Generate and insert data
        datasets = [
            ("sales", generate_sales_data(500), "Sales transactions"),
            ("users", generate_user_analytics(300), "User analytics"),
            ("inventory", generate_inventory_data(150), "Inventory management"),
            ("employees", generate_employee_data(100), "Employee records")
        ]
        
        for collection_name, data, description in datasets:
            # Clear existing data
            db[collection_name].delete_many({})
            
            # Insert new data
            result = db[collection_name].insert_many(data)
            
            print(f"✅ {collection_name.capitalize()}")
            print(f"   Description: {description}")
            print(f"   Records inserted: {len(result.inserted_ids)}")
            print()
        
        # Show summary
        print("=" * 60)
        print("📊 Sample Data Summary")
        print("=" * 60)
        print(f"Database: powerbi_sample_data")
        print(f"Collections: {', '.join([d[0] for d in datasets])}")
        print(f"Total records: {sum([len(d[1]) for d in datasets])}")
        print()
        print("💡 Connection String for Dashboard:")
        print(f"   {connection_string}")
        print()
        print("🚀 You can now use these collections in your PowerBI Dashboard!")
        print()
        
        # Save sample queries
        sample_queries = {
            "sales": [
                {"description": "All sales", "query": "{}"},
                {"description": "High value sales", "query": '{"revenue": {"$gt": 5000}}'},
                {"description": "Sales in 2023", "query": '{"date": {"$regex": "^2023"}}'},
                {"description": "North region sales", "query": '{"region": "North"}'}
            ],
            "users": [
                {"description": "All users", "query": "{}"},
                {"description": "Premium users", "query": '{"subscription_type": "Premium"}'},
                {"description": "Active users", "query": '{"is_active": true}'},
                {"description": "Users with 50+ sessions", "query": '{"sessions": {"$gte": 50}}'}
            ],
            "inventory": [
                {"description": "All items", "query": "{}"},
                {"description": "Items needing reorder", "query": '{"needs_reorder": true}'},
                {"description": "Electronics category", "query": '{"category": "Electronics"}'},
                {"description": "Low stock items", "query": '{"stock_level": {"$lt": 100}}'}
            ],
            "employees": [
                {"description": "All employees", "query": "{}"},
                {"description": "Engineering department", "query": '{"department": "Engineering"}'},
                {"description": "Remote employees", "query": '{"is_remote": true}'},
                {"description": "High performers", "query": '{"performance_score": {"$gte": 4.0}}'}
            ]
        }
        
        print("📝 Sample MongoDB Queries:")
        print("=" * 60)
        for collection, queries in sample_queries.items():
            print(f"\n{collection.upper()}:")
            for q in queries:
                print(f"  • {q['description']}: {q['query']}")
        
        client.close()
        print("\n✅ Setup complete!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("\n💡 Make sure MongoDB is running!")
        print("   Check your connection string and try again.")

def main():
    """Main function"""
    print("=" * 60)
    print("Sample Data Generator for Personal PowerBI Dashboard")
    print("=" * 60)
    print()
    
    # Get connection string
    default_conn = "mongodb://localhost:27017/"
    print(f"Default connection: {default_conn}")
    custom_conn = input("Enter custom connection string (or press Enter for default): ").strip()
    
    connection_string = custom_conn if custom_conn else default_conn
    
    print()
    confirmation = input("This will create/overwrite 'powerbi_sample_data' database. Continue? (y/n): ")
    
    if confirmation.lower() == 'y':
        print()
        insert_sample_data(connection_string)
    else:
        print("❌ Cancelled")

if __name__ == "__main__":
    main()
