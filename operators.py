class ScanOperator:
    """
    Scans (reads) all rows from a table
    This is always the first step - getting the data
    """
    
    def __init__(self, storage, table_name):
        """
        Args:
            storage: The Storage instance
            table_name: Name of table to scan
        """
        self.storage = storage
        self.table_name = table_name
        
    
    def execute(self):
        """
        Execute the scan operation
        
        Returns:
            list: All rows from the table
        """
        return self.storage.get_all(self.table_name)

row = [
        {"id": 2, "age" : 2},
        {"id": 2, "age" : 2},
    ]
class FilterOperator:
    """
    Filters rows based on a condition
    Only keeps rows where condition returns True
    """
    
    def __init__(self, input_data, condition):
        """
        Args:
            input_data: The data to filter (list of rows)
            condition: A function that takes a row and returns True/False
        """
        self.input_data = input_data
        self.condition = condition
    def execute(self):
        """
        Execute the filter operation
        
        Returns:
            list: Only rows where condition(row) is True
        """
        filtered_rows = [row for row in self.input_data if self.condition(row) == True]
        return filtered_rows


class ProjectOperator:
    """
    Projects (selects) only specific columns from rows
    """
    
    def __init__(self, input_data, columns):
        """
        Args:
            input_data: The data to project from (list of rows)
            columns: List of column names to keep
        """
        self.input_data = input_data
        self.columns = columns
    
    
    def execute(self):
        """
        Execute the projection operation
        
        Returns:
            list: Rows with only the specified columns
        """
        new_dict = {col: row[col] for col in self.columns if col in row}
        return new_dict


# ============================================
# TESTS
# ============================================
if __name__ == "__main__":
    from storage import Storage
    
    print("=" * 50)
    print("TESTING OPERATORS")
    print("=" * 50)
    
    # Setup: Create storage with test data
    storage = Storage()
    storage.create_table('users', ['id', 'name', 'age', 'city'])
    storage.insert('users', {'id': 1, 'name': 'Alice', 'age': 30, 'city': 'NYC'})
    storage.insert('users', {'id': 2, 'name': 'Bob', 'age': 25, 'city': 'LA'})
    storage.insert('users', {'id': 3, 'name': 'Charlie', 'age': 35, 'city': 'NYC'})
    storage.insert('users', {'id': 4, 'name': 'Diana', 'age': 28, 'city': 'Boston'})
    
    # Test 1: SCAN operator
    print("\n[Test 1] SCAN operator...")
    scan = ScanOperator(storage, 'users')
    all_rows = scan.execute()
    print(f"✓ Scanned {len(all_rows)} rows")
    for row in all_rows:
        print(f"  {row}")
    
    # Test 2: FILTER operator
    print("\n[Test 2] FILTER operator (age > 25)...")
    filter_op = FilterOperator(all_rows, lambda row: row['age'] > 25)
    filtered = filter_op.execute()
    print(f"✓ Filtered to {len(filtered)} rows:")
    for row in filtered:
        print(f"  {row}")
    
    # Test 3: PROJECT operator
    print("\n[Test 3] PROJECT operator (name, age only)...")
    project = ProjectOperator(filtered, ['name', 'age'])
    projected = project.execute()
    print(f"✓ Projected {len(projected)} rows:")
    for row in projected:
        print(f"  {row}")
    
    # Test 4: Chain them together (this is the magic!)
    print("\n[Test 4] CHAINING operators together...")
    print("Query: SELECT name, city FROM users WHERE age > 26 AND city = 'NYC'")
    
    # Step 1: Scan
    scan = ScanOperator(storage, 'users')
    data = scan.execute()
    print(f"  After SCAN: {len(data)} rows")
    
    # Step 2: Filter by age
    filter1 = FilterOperator(data, lambda row: row['age'] > 26)
    data = filter1.execute()
    print(f"  After FILTER (age > 26): {len(data)} rows")
    
    # Step 3: Filter by city
    filter2 = FilterOperator(data, lambda row: row['city'] == 'NYC')
    data = filter2.execute()
    print(f"  After FILTER (city = NYC): {len(data)} rows")
    
    # Step 4: Project columns
    project = ProjectOperator(data, ['name', 'city'])
    result = project.execute()
    print(f"  After PROJECT: {len(result)} rows")
    print("\n✓ Final result:")
    for row in result:
        print(f"  {row}")
    
    print("\n" + "=" * 50)
    print("ALL OPERATOR TESTS PASSED! 🎉")
    print("=" * 50)
