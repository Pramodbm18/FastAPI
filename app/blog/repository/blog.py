

from sqlalchemy.orm import Session
from blog import models, schemas
from fastapi import HTTPException, status, Response 

def get_all(db : Session):
    blogs = db.query(models.Blog).all()
    return blogs

def create(request: schemas.Blog, db : Session):
    new_blog = models.Blog(title=request.title, body=request.body, published=request.published,user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def destroy(id: int, db : Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with id {id} not found')
    db.delete(blog)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)
    
def update(id: int, request: schemas.Blog, db : Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with id {id} not found')
    blog.title = request.title
    blog.body = request.body
    blog.published = request.published
    db.commit()
    return 'Blog updated successfully'

def show(id: int, db : Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    # If the blog with the given id is not found, return a 404 response
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with id {id} not found')  
    return blog