from storage import Storage
from parser import SimpleParser
from executor import Executor


class QueryEngine:
    """
    Main query engine that coordinates everything
    This is what users interact with
    """
    
    def __init__(self):
        """
        Initialize the query engine with storage, parser, and executor
        """
        # TODO: Create instances of Storage, Parser, and Executor
        self.storage = Storage()
        self.parser = SimpleParser()
        self.executor = Executor(self.storage)
    def create_table(self, name, columns, types=None):
        """
        Create a new table
        
        Args:
            name: Table name
            columns: List of column names
            types: Optional list of column types
        """
        # TODO: Delegate to storage
        self.storage.create_table(name=name, columns=columns, types=types)
    
    def insert(self, table_name, row):
        """
        Insert a row into a table
        
        Args:
            table_name: Name of table
            row: Dictionary with column:value pairs
        """
        # TODO: Delegate to storage
        self.storage.insert(table_name, row)
    
    def execute(self, sql):
        """
        Execute a SQL query and return results
        
        Args:
            sql: SQL query string
            
        Returns:
            list: Query results
        """
        # TODO:
        # 1. Parse SQL into plan using parser
        # 2. Execute plan using executor
        # 3. Return results
        plans = self.parser.parse(sql)
        results = self.executor.execute(plans)
        return results
    
    def show_tables(self):
        """
        Show all tables in the database
        
        Returns:
            list: List of table names
        """
        
        # TODO: Return list of table names from storage
        return [ tables for tables in self.storage.tables.keys()]
    
    def describe_table(self, table_name):
        """
        Show table schema
        
        Args:
            table_name: Name of table
            
        Returns:
            dict: Table information
        """
        # TODO: Get table info from storage
        table_info = self.storage.get_table_info(table_name)
        return table_info


# ============================================
# TESTS - THIS IS YOUR COMPLETE QUERY ENGINE!
# ============================================
if __name__ == "__main__":
    print("=" * 60)
    print("COMPLETE QUERY ENGINE DEMO")
    print("=" * 60)
    
    # Create the engine
    engine = QueryEngine()
    
    # Create tables
    print("\n📊 Creating tables...")
    engine.create_table('users', 
                       columns=['id', 'name', 'age', 'city', 'salary'],
                       types=['int', 'string', 'int', 'string', 'int'])
    
    engine.create_table('orders',
                       columns=['id', 'user_id', 'product', 'amount'],
                       types=['int', 'int', 'string', 'int'])
    
    print("✓ Tables created")
    
    # Insert data
    print("\n📝 Inserting data...")
    engine.insert('users', {'id': 1, 'name': 'Alice', 'age': 30, 'city': 'NYC', 'salary': 100000})
    engine.insert('users', {'id': 2, 'name': 'Bob', 'age': 25, 'city': 'LA', 'salary': 80000})
    engine.insert('users', {'id': 3, 'name': 'Charlie', 'age': 35, 'city': 'NYC', 'salary': 120000})
    engine.insert('users', {'id': 4, 'name': 'Diana', 'age': 28, 'city': 'Boston', 'salary': 90000})
    
    engine.insert('orders', {'id': 1, 'user_id': 1, 'product': 'Laptop', 'amount': 1200})
    engine.insert('orders', {'id': 2, 'user_id': 1, 'product': 'Mouse', 'amount': 50})
    engine.insert('orders', {'id': 3, 'user_id': 3, 'product': 'Keyboard', 'amount': 100})
    
    print("✓ Data inserted")
    
    # Show tables
    print("\n📋 Available tables:")
    tables = engine.show_tables()
    for table in tables:
        print(f"  - {table}")
    
    # Describe a table
    print("\n📋 Users table schema:")
    info = engine.describe_table('users')
    print(f"  {info}")
    
    # Execute queries
    print("\n" + "=" * 60)
    print("RUNNING SQL QUERIES")
    print("=" * 60)
    
    # Query 1
    print("\n[Query 1] SELECT * FROM users")
    results = engine.execute("SELECT * FROM users")
    print(f"✓ {len(results)} rows returned")
    
    # Query 2
    print("\n[Query 2] SELECT name, age FROM users WHERE age > 25")
    results = engine.execute("SELECT name, age FROM users WHERE age > 25")
    print(f"✓ {len(results)} rows returned:")
    for row in results:
        print(f"  {row}")
    
    # Query 3
    print("\n[Query 3] SELECT name, salary FROM users WHERE age > 26 AND city = 'NYC'")
    results = engine.execute("SELECT name, salary FROM users WHERE age > 26 AND city = 'NYC'")
    print(f"✓ {len(results)} rows returned:")
    for row in results:
        print(f"  {row}")
    
    # Query 4
    print("\n[Query 4] SELECT * FROM orders WHERE amount > 100")
    results = engine.execute("SELECT * FROM orders WHERE amount > 100")
    print(f"✓ {len(results)} rows returned:")
    for row in results:
        print(f"  {row}")
    
    # Query 5
    print("\n[Query 5] SELECT product FROM orders WHERE user_id = 1")
    results = engine.execute("SELECT product FROM orders WHERE user_id = 1")
    print(f"✓ {len(results)} rows returned:")
    for row in results:
        print(f"  {row}")
    
    print("\n" + "=" * 60)
    print("🎉 QUERY ENGINE WORKING PERFECTLY!")
    print("=" * 60)
    
    # Summary
    print("\n📊 What you built:")
    print("  ✅ Storage layer (in-memory tables)")
    print("  ✅ Operators (Scan, Filter, Project)")
    print("  ✅ Executor (chains operators)")
    print("  ✅ Parser (SQL → Physical Plans)")
    print("  ✅ Query Engine (complete system!)")
    print("\n🚀 You now have a working mini-database!")
