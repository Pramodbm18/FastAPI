from sqlalchemy import create_engine # Import create_engine from sqlalchemy module
from sqlalchemy.ext.declarative import declarative_base # Import declarative_base from sqlalchemy.ext.declarative module
from sqlalchemy.orm import sessionmaker # Import sessionmaker from sqlalchemy.orm module
# Database URL
SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"
# Create the database engine
engine = create_engine(SQLALCHEMY_DATABASE_URL,connect_args={"check_same_thread": False})
# Create a session local class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Create a base class for our models
Base = declarative_base()

def get_db():
    db = SessionLocal()  
    try:
        yield db
    finally:
        db.close()
