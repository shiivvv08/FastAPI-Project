from fastapi import FastAPI , HTTPException , Depends 
from database import engine , session_local
import models , schemas
from sqlalchemy.orm import Session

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
    
    
    

    
    