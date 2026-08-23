from pydantic import BaseModel

# input schema
class blogcreate(BaseModel):
    title: str
    content: str
    
# output schema
class blogresponse(BaseModel):
    id:int
    title:str
    content:str
    
    class Config:
        from_attributes = True
        
class usercreate(BaseModel):
    username : str
    age : int
    email : str
    password : str
    
class user_response(BaseModel):
    id : int
    username : str
    email : str
    
class user_login(BaseModel):
    email : str
    password : str