

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url="postgresql+psycopg://postgres:neethu@localhost:5432/test_database"
engine=create_engine(db_url)
session=sessionmaker(autoflush=False,autocommit=False,bind=engine)