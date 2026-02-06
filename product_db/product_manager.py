from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Create a SQLite engine and session
engine = create_engine('sqlite:///products.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()
