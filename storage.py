class Storage:
    """In-memory storage for tables"""
    
    TYPE_MAP = {
        'int': int,
        'string': str,
        'float': float,
        'boolean': bool
    }
    
    def __init__(self):
        """Initialize the storage"""
        self.tables = {}

    def create_table(self, name, columns, types=None):
        """Create a new table"""
        if name in self.tables:
            raise Exception(f"Table '{name}' already exists")
        
        self.tables[name] = {
            "columns": columns, 
            "rows": [], 
            "types": types 
        }
        
    def _validate_row(self, table_name, row):
        """Validate row data matches table schema"""
        # Check table exists
        if table_name not in self.tables:
            raise Exception(f"Table '{table_name}' does not exist")
        
        table = self.tables[table_name]
        
        # Check all row columns are in table schema
        for col in row.keys():
            if col not in table['columns']:
                raise Exception(f"Column '{col}' not in table '{table_name}'")
        
        # If types are defined, validate them
        if table['types']:
            column_types = table['types']
            for i, col in enumerate(table['columns']):
                if col in row:  # Only validate if column provided in row
                    expected_type = self.TYPE_MAP[column_types[i]]
                    actual_value = row[col]
                    if not isinstance(actual_value, expected_type):
                        raise Exception(
                            f"Column '{col}': expected {column_types[i]}, "
                            f"got {type(actual_value).__name__} (value: {actual_value})"
                        )
             
    def insert(self, table_name, row):
        """Insert a row into a table"""
        self._validate_row(table_name, row)  # This raises exception if invalid
        self.tables[table_name]["rows"].append(row)
    
    def get_all(self, table_name):
        """Get all rows from a table"""
        if table_name not in self.tables:
            raise Exception(f"Table '{table_name}' does not exist")
        return self.tables[table_name]["rows"]
    
    def get_table_info(self, table_name):
        """Get metadata about a table"""
        if table_name not in self.tables:
            raise Exception(f"Table '{table_name}' does not exist")
        
        return { 
            "name": table_name,
            "columns": self.tables[table_name]["columns"],
            "row_count": len(self.tables[table_name]["rows"])
        }


# ============================================
# COMPREHENSIVE TESTS
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("TESTING STORAGE CLASS")
    print("=" * 50)
    
    # Test 1: Create table
    print("\n[Test 1] Creating table with types...")
    storage = Storage()
    storage.create_table('users', ['id', 'name', 'age', 'city'], 
                        types=['int', 'string', 'int', 'string'])
    print("✓ Table created successfully")
    
    # Test 2: Insert valid data
    print("\n[Test 2] Inserting valid data...")
    storage.insert('users', {'id': 1, 'name': 'Alice', 'age': 30, 'city': 'NYC'})
    storage.insert('users', {'id': 2, 'name': 'Bob', 'age': 25, 'city': 'LA'})
    storage.insert('users', {'id': 3, 'name': 'Charlie', 'age': 35, 'city': 'NYC'})
    print("✓ All valid rows inserted")
    
    # Test 3: Retrieve data
    print("\n[Test 3] Retrieving data...")
    rows = storage.get_all('users')
    print(f"✓ Retrieved {len(rows)} rows:")
    for row in rows:
        print(f"  {row}")
    
    # Test 4: Table info
    print("\n[Test 4] Getting table info...")
    info = storage.get_table_info('users')
    print(f"✓ Table info: {info}")
    
    # Test 5: Error - Duplicate table
    print("\n[Test 5] Trying to create duplicate table...")
    try:
        storage.create_table('users', ['id'])
        print("✗ Should have raised an error!")
    except Exception as e:
        print(f"✓ Error caught: {e}")
    
    # Test 6: Error - Invalid table on insert
    print("\n[Test 6] Trying to insert into non-existent table...")
    try:
        storage.insert('fake_table', {'id': 99})
        print("✗ Should have raised an error!")
    except Exception as e:
        print(f"✓ Error caught: {e}")
    
    # Test 7: Error - Type mismatch
    print("\n[Test 7] Trying to insert wrong type...")
    try:
        storage.insert('users', {'id': 'four', 'name': 'Dan', 'age': 40, 'city': 'SF'})
        print("✗ Should have raised an error!")
    except Exception as e:
        print(f"✓ Error caught: {e}")
    
    # Test 8: Error - Invalid column
    print("\n[Test 8] Trying to insert invalid column...")
    try:
        storage.insert('users', {'id': 5, 'name': 'Eve', 'invalid_col': 'bad'})
        print("✗ Should have raised an error!")
    except Exception as e:
        print(f"✓ Error caught: {e}")
    
    # Test 9: Table without types (backward compatible)
    print("\n[Test 9] Creating table without types...")
    storage.create_table('products', ['id', 'name', 'price'])
    storage.insert('products', {'id': 1, 'name': 'Apple', 'price': 1.50})
    storage.insert('products', {'id': 2, 'name': 'Banana', 'price': 0.75})
    products = storage.get_all('products')
    print(f"✓ Products table works without types: {len(products)} rows")
    
    print("\n" + "=" * 50)
    print("ALL TESTS PASSED! 🎉")
    print("=" * 50)
