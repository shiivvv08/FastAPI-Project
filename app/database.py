from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

DATABASE_URL = "sqlite:///./blog.db"

engine = create_engine(DATABASE_URL)
session_local = sessionmaker(bind=engine)
Base = declarative_base()

def get_db():
    
    db = session_local()
    
    try:
        yield db
    finally:
        db.close()
        
        