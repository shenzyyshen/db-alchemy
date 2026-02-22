# db-alchemy — SQLAlchemy ORM Practice

Practicing the SQLAlchemy ORM layer with a product database.

## What is the ORM approach?

Instead of writing raw SQL, you define Python classes that map to database tables.
SQLAlchemy generates the SQL for you:

```python
# Raw SQL approach
connection.execute(text("SELECT * FROM products"))

# ORM approach
session.query(Product).all()
```

## Setup

```bash
pip install -r requirements.txt
python product_db/product_manager.py
```

## Project Structure

```
db-alchemy/
├── product_db/
│   └── product_manager.py   # ORM setup: engine, base, session
└── requirements.txt
```

## Key Learnings

- The difference between raw SQL (`text()`) and the ORM layer
- How `declarative_base()`, `Column`, and `sessionmaker` work together
- Why sessions are used for ORM vs direct connections for raw SQL
- SQLAlchemy handles table creation, type mapping, and query building
