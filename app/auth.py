from fastapi import FastAPI , HTTPException, status , Header , Depends
from jose import JWTError , jwt
from datetime import datetime , timezone , timedelta
import bcrypt

SECRET_KEY = "BLOG"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(data : dict , expire_delta : timedelta | None = None):
    to_encode = data.copy()
    
    if expire_delta:
        expire = datetime.now(timezone.utc) + timedelta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        
    to_encode.update({"exp" : expire})
    
    encoded_token = jwt.encode(to_encode , SECRET_KEY , algorithm = ALGORITHM)
    return encoded_token

def verify_token(token : str):
    
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload
    
    

    except jwt.JWTError:
        print("Invalid token id ")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid credential"
        )
        
def hash_password(password : str):
        
    return bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    ).decode('utf-8')
    
def verify_password(plain_password : str , hashed_password : str):
    return bcrypt.checkpw(
        plain_password.encode('utf-8'),
        hashed_password.encode('utf-8')
    )
        
    
    
    
    