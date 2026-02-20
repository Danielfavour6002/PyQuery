from operators import ScanOperator, FilterOperator, ProjectOperator


class Executor:
    """
    Executes a physical plan by chaining operators together
    """
    
    def __init__(self, storage):
        """
        Args:
            storage: The Storage instance to use for SCAN operations
        """
        self.storage = storage
    
    def execute(self, plan):
        """
        Execute a physical plan
        
        Args:
            plan: List of operation steps
                Each step is a dict with 'operation' key and operation-specific keys
                
        Returns:
            list: Final result rows
            
        Example plan:
            [
                {'operation': 'SCAN', 'table': 'users'},
                {'operation': 'FILTER', 'condition': lambda row: row['age'] > 25},
                {'operation': 'PROJECT', 'columns': ['name', 'age']}
            ]
        """
        # TODO: 
        # 1. Start with data = None
        # 2. Loop through each step in the plan
        # 3. Based on step['operation'], create the right operator
        # 4. Execute it and update data
        # 5. Return final data
        
        data = None
        for step in plan:
            operation = step["operation"]
            if operation == "SCAN":
                table_name = step["table"]
                scan_op = ScanOperator(self.storage, table_name)
                data = scan_op.execute()
            if operation == "FILTER":
                condition = step["condition"]
                filt_op = FilterOperator(data, condition)
                data = filt_op.execute()
            if operation == "PROJECT":
                columns = step["columns"]
                proj_op = ProjectOperator(data, columns)
                data = proj_op.execute()
        return data
            
            


# ============================================
# TESTS
# ============================================
if __name__ == "__main__":
    from storage import Storage
    
    print("=" * 60)
    print("TESTING EXECUTOR")
    print("=" * 60)
    
    # Setup storage with test data
    storage = Storage()
    storage.create_table('users', ['id', 'name', 'age', 'city', 'salary'])
    storage.insert('users', {'id': 1, 'name': 'Alice', 'age': 30, 'city': 'NYC', 'salary': 100000})
    storage.insert('users', {'id': 2, 'name': 'Bob', 'age': 25, 'city': 'LA', 'salary': 80000})
    storage.insert('users', {'id': 3, 'name': 'Charlie', 'age': 35, 'city': 'NYC', 'salary': 120000})
    storage.insert('users', {'id': 4, 'name': 'Diana', 'age': 28, 'city': 'Boston', 'salary': 90000})
    storage.insert('users', {'id': 5, 'name': 'Eve', 'age': 32, 'city': 'NYC', 'salary': 110000})
    
    executor = Executor(storage)
    
    # Test 1: Simple scan
    print("\n[Test 1] Query: SELECT * FROM users")
    plan1 = [
        {'operation': 'SCAN', 'table': 'users'}
    ]
    result = executor.execute(plan1)
    print(f"✓ Result: {len(result)} rows")
    for row in result:
        print(f"  {row}")
    
    # Test 2: Scan + Filter
    print("\n[Test 2] Query: SELECT * FROM users WHERE age > 30")
    plan2 = [
        {'operation': 'SCAN', 'table': 'users'},
        {'operation': 'FILTER', 'condition': lambda row: row['age'] > 30}
    ]
    result = executor.execute(plan2)
    print(f"✓ Result: {len(result)} rows")
    for row in result:
        print(f"  {row}")
    
    # Test 3: Scan + Filter + Project
    print("\n[Test 3] Query: SELECT name, age FROM users WHERE age > 25")
    plan3 = [
        {'operation': 'SCAN', 'table': 'users'},
        {'operation': 'FILTER', 'condition': lambda row: row['age'] > 25},
        {'operation': 'PROJECT', 'columns': ['name', 'age']}
    ]
    result = executor.execute(plan3)
    print(f"✓ Result: {len(result)} rows")
    for row in result:
        print(f"  {row}")
    
    # Test 4: Multiple filters
    print("\n[Test 4] Query: SELECT name, salary FROM users WHERE age > 26 AND city = 'NYC'")
    plan4 = [
        {'operation': 'SCAN', 'table': 'users'},
        {'operation': 'FILTER', 'condition': lambda row: row['age'] > 26},
        {'operation': 'FILTER', 'condition': lambda row: row['city'] == 'NYC'},
        {'operation': 'PROJECT', 'columns': ['name', 'salary']}
    ]
    result = executor.execute(plan4)
    print(f"✓ Result: {len(result)} rows")
    for row in result:
        print(f"  {row}")
    
    # Test 5: Complex query
    print("\n[Test 5] Query: SELECT name FROM users WHERE salary > 95000 AND age < 35")
    plan5 = [
        {'operation': 'SCAN', 'table': 'users'},
        {'operation': 'FILTER', 'condition': lambda row: row['salary'] > 95000},
        {'operation': 'FILTER', 'condition': lambda row: row['age'] < 35},
        {'operation': 'PROJECT', 'columns': ['name']}
    ]
    result = executor.execute(plan5)
    print(f"✓ Result: {len(result)} rows")
    for row in result:
        print(f"  {row}")
    
    print("\n" + "=" * 60)
    print("ALL EXECUTOR TESTS PASSED! 🎉")
    print("=" * 60)