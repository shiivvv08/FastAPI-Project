from fastapi import FastAPI , Request , requests
import uvicorn
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse


app = FastAPI()

# limiter = Limiter(key_func=get_remote_address)
# app.state.limiter = limiter

# # error handlin
# @app.exception_handler(RateLimitExceeded)
# def rate_limit_handler(request: Request, exc = RateLimitExceeded):
#     return JSONResponse(
#         status_code=429,
#         content={
#             "message": "too many requests"
#         }
#     )
    
# @app.get("/home") #route
# @limiter.limit("5/minutes")
# def get_home(request : Request):
#     return{
#         "message": "hello from fastapi"
#     }
    
    

    

    
