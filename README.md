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
