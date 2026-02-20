# PyQuery

A lightweight, in-memory SQL query engine built in Python from scratch. MiniDB demonstrates the core architecture and concepts of database systems without external dependencies.

## 🎯 What is PyQuery?

PyQuery is an educational query engine that:
- Stores data in memory using Python data structures
- Parses SQL queries into executable plans
- Executes queries using an operator-based pipeline
- Supports basic SQL operations (SELECT, WHERE, multiple conditions)

This project was built to understand how real database systems like PostgreSQL and MySQL work internally.

## ✨ Features

- **In-memory storage** with type validation
- **SQL Parser** that converts SQL strings to execution plans
- **Query Executor** with operator pipeline (Scan → Filter → Project)
- **Type system** supporting int, string, float, boolean
- **WHERE clauses** with multiple conditions (AND)
- **Column projection** (SELECT specific columns or *)

## 📦 Installation

No external dependencies required! Just Python 3.7+
```bash
git clone <your-repo-url>
cd minidb
```

## 🚀 Quick Start
```python
from query_engine import QueryEngine

# Create engine
engine = QueryEngine()

# Create table
engine.create_table('users', 
                   columns=['id', 'name', 'age', 'city'],
                   types=['int', 'string', 'int', 'string'])

# Insert data
engine.insert('users', {'id': 1, 'name': 'Alice', 'age': 30, 'city': 'NYC'})
engine.insert('users', {'id': 2, 'name': 'Bob', 'age': 25, 'city': 'LA'})

# Run SQL queries!
results = engine.execute("SELECT name, age FROM users WHERE age > 25")
print(results)
# Output: [{'name': 'Alice', 'age': 30}]
```

## 📚 Usage Examples

### Create and populate a table
```python
engine.create_table('products', 
                   columns=['id', 'name', 'price'],
                   types=['int', 'string', 'float'])

engine.insert('products', {'id': 1, 'name': 'Laptop', 'price': 999.99})
engine.insert('products', {'id': 2, 'name': 'Mouse', 'price': 29.99})
```

### Query with WHERE conditions
```python
# Single condition
results = engine.execute("SELECT * FROM products WHERE price > 50")

# Multiple conditions
results = engine.execute("SELECT name FROM users WHERE age > 25 AND city = 'NYC'")
```

### Project specific columns
```python
# Select all columns
results = engine.execute("SELECT * FROM users")

# Select specific columns
results = engine.execute("SELECT name, age FROM users")
```

### Show available tables
```python
tables = engine.show_tables()
print(tables)  # ['users', 'products']
```

### Describe table schema
```python
info = engine.describe_table('users')
print(info)
# {'name': 'users', 'columns': ['id', 'name', 'age', 'city'], 'row_count': 2}
```

## 🏗️ Architecture

PyQuery follows the classic database architecture:
```
SQL Query
    ↓
PARSER (converts SQL to logical plan)
    ↓
PLANNER (creates physical execution plan)
    ↓
EXECUTOR (runs operators in pipeline)
    ↓
STORAGE (in-memory data structures)
    ↓
Results
```

### Components

- **Storage Layer** (`storage.py`) - Manages tables and data in memory
- **Operators** (`operators.py`) - Building blocks for query execution
  - ScanOperator - Reads data from tables
  - FilterOperator - Filters rows by conditions
  - ProjectOperator - Selects specific columns
- **Executor** (`executor.py`) - Chains operators to execute plans
- **Parser** (`parser.py`) - Converts SQL strings to execution plans
- **Query Engine** (`query_engine.py`) - Main interface that ties everything together

## 🧪 Running Tests
```bash
# Test individual components
python storage.py
python operators.py
python executor.py
python parser.py

# Run complete system
python query_engine.py
```

## 🎓 What I Learned

Building PyQuery taught me:
- How database query engines parse and execute SQL
- Operator-based query execution pipelines
- Converting declarative queries (SQL) into imperative execution plans
- Type systems and schema validation
- The importance of separating concerns (storage, parsing, execution)
- How real databases like PostgreSQL work under the hood

## 🚧 Current Limitations

- In-memory only (data lost when program ends)
- No JOIN operations
- No aggregations (COUNT, SUM, AVG, etc.)
- No ORDER BY or LIMIT
- No indexes (full table scans only)
- Basic error handling

## 🔮 Future Enhancements

Potential features to add:
- [ ] JOIN operations (INNER, LEFT, RIGHT)
- [ ] Aggregation functions (COUNT, SUM, AVG, MIN, MAX)
- [ ] GROUP BY clause
- [ ] ORDER BY and LIMIT
- [ ] Indexes for faster queries
- [ ] Persistence (save/load from disk)
- [ ] Query optimization
- [ ] Transaction support
- [ ] CSV/JSON import/export

## 📖 Learning Resources

This project was inspired by:
- [How Query Engines Work](https://howqueryengineswork.com/) by Andy Grove
- [Database Internals](https://www.databass.dev/) by Alex Petrov
- PostgreSQL and SQLite source code

## 🤝 Contributing

This is an educational project, but suggestions and improvements are welcome!

## 📝 License

MIT License - feel free to use this for learning!

## 👤 Author

Built as a learning project to understand database internals.

---

**⭐ If you found this helpful for learning, give it a star!**
```

---

## **Create These Files**

1. **README.md** - Copy the markdown above
2. **.gitignore** (if using git):
```
__pycache__/
*.pyc
*.pyo
.DS_Store
venv/
.vscode/
.idea/
```

3. **requirements.txt** (even though you have no dependencies):
```
# No external dependencies required!
# Python 3.7+ only
