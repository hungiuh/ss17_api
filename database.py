from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "mysql+pymysql://root:123456@localhost:3306/data12"

engine = create_engine(DB_URL)
session_local = sessionmaker(autocommit=False, bind=engine, autoflush=False)

Base = declarative_base()

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()