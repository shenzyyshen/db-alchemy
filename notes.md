# Dev Notes

## SQLAlchemy ORM Setup
- `create_engine('sqlite:///products.db')` creates a connection to the DB file
- `declarative_base()` is the base class all ORM models inherit from
- `sessionmaker(bind=engine)` creates a Session factory bound to the engine

## ORM Model Definition
- Inherit from `Base = declarative_base()`
- Use `Column(Type)` to define fields: `Column(Integer)`, `Column(String)`, `Column(Float)`
- `__tablename__` sets the table name in the database
- SQLAlchemy creates the table automatically with `Base.metadata.create_all(engine)`

## Session vs Connection
- `session` is for ORM operations: `session.add()`, `session.query()`, `session.commit()`
- `connection` (from `engine.connect()`) is for raw SQL with `text()`
- Sessions track object state and support rollback; connections are more direct
