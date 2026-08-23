from sqlalchemy import Integer,String,Column,Row,Text
from app.database import Base 

# blog table
class Blog(Base):
    __tablename__ = "blog"
    
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String)
    content = Column(Text)
    
    
class User(Base):
    
    __tablename__ = "users"
    
    id = Column(Integer , unique=True , primary_key=True , autoincrement=True)
    username = Column(String(50) , nullable=False)
    email = Column(String(50) , nullable=False , unique=True)
    age = Column(Integer , nullable=False )
    password = Column(String(100) , unique=True , nullable=False)
    
    
    
    
    