# Dev Notes

## SQLAlchemy ORM Setup
- `create_engine('sqlite:///products.db')` creates a connection to the DB file
- `declarative_base()` is the base class all ORM models inherit from
- `sessionmaker(bind=engine)` creates a Session factory bound to the engine
