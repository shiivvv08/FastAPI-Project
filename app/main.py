from fastapi import FastAPI , HTTPException , Depends 
from app.database import engine , session_local , get_db
import app.models as models , app.schemas as schemas
from sqlalchemy.orm import Session
from app.models import User
from app.auth import create_access_token , verify_token , hash_password , verify_password
from app.schemas import user_login , user_response

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# db dependency - function jo hum routes me use kr sake
def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()
        
# home route
@app.get("/home")
def get_home():
    return {
        "message": "blog api created"
    }
    
# create blog
@app.post("/blogs", response_model=schemas.blogresponse)
def post_blogs(blog:schemas.blogcreate, db:Session = Depends(get_db)):
    new_blog = models.Blog(
        title = blog.title,
        content = blog.content
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

# read blog
@app.get("/blogs", response_model=list[schemas.blogresponse])
def get_blogs(db : Session = Depends(get_db)):
    return db.query(models.Blog).all()

# by id
@app.get("/blogs_id/{blog_id}", response_model=schemas.blogresponse)
def blog_id(id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    
    
    if not blog:
        raise HTTPException(
            status_code=402,
            detail = "blog not found"
        )
    return blog 

# put method
@app.put("/blogs/{id}", response_model=schemas.blogresponse)
def put_blog(id : int ,blog: schemas.blogcreate, db: Session = Depends(get_db)):
    
    update_blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    
    if not update_blog:
        raise HTTPException(
            status_code=404,
            details = "blog not found"
        )
    update_blog.title = blog.title
    update_blog.content = blog.content

    db.commit()
    return update_blog 
        
# delete blog
@app.delete("/blog/{id}")
def delete_blog(id : int, db : Session = Depends(get_db)):
    delete_blog = db.query(models.Blog).filter(models.Blog.id == id)
    
    if not delete_blog.first():
        raise HTTPException(
            status_code=402, details = "blog not found"
        )
    delete_blog.delete()
    db.commit()
    return {
        "message": "blog deleted successfully !"
    }
    
    
    
@app.post("/user" )
def create_user(user : schemas.usercreate , db : Session = Depends(get_db)):
    
    existing_user = db.query(User).filter(User.email == user.email).first()
    
    if existing_user:
        raise HTTPException(
            #"message" : "please use another email "
            status_code=409,
            detail="user already exist"
            
        )
    
    hashed_password = hash_password(user.password)
    
    new_user = User(
        username = user.username,
        age = user.age ,
        email = user.email,
        password = hashed_password
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user

@app.post("/login")
def login(user : schemas.user_login , db : Session = Depends(get_db)):
    
    existing_user = db.query(User).filter(User.email == user.email).first()
    
    if not existing_user:
        raise HTTPException(
            status_code=404,
            detail="user not found"
        )
        
    if not verify_password(user.password, existing_user.password):
        raise HTTPException(
            status_code=401,
            detail="invalid password"
        )
    
    # if existing_user.password != user.password:
    #     raise HTTPException(
    #         status_code=401,
    #         detail="invalid password"
    #     )
    
    access_token = create_access_token(data={"sub": existing_user.email})
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }