
from fastapi import APIRouter, Depends, status # Import FastAPI class from fastapi module
from sqlalchemy.orm import Session
from blog import schemas,database
from blog.repository import blog
from blog.oauth2 import get_current_user


router = APIRouter(
    prefix='/blog',
    tags = ['Blogs']
)
get_db = database.get_db

@router.get('/', response_model=list[schemas.ShowBlog]) # Path operation to get all blogs
def all(db : Session = Depends(get_db),current_user: schemas.User = Depends(get_current_user)):
   return blog.get_all(db)

# Path operation to get a blog by id 
@router.post('/', status_code=status.HTTP_201_CREATED) # Path operation with request body
def create(request: schemas.Blog,db : Session = Depends(get_db),current_user: schemas.User = Depends(get_current_user)):
    return blog.create(request, db)

# Path operation to delete a blog by id
@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT) # Path operation to delete a blog by id
def destroy(id: int, db : Session = Depends(get_db),current_user: schemas.User = Depends(get_current_user)):
   return blog.destroy(id, db)

# Path operation to update a blog by id
@router.put('/{id}', status_code=status.HTTP_202_ACCEPTED) # Path operation to update a blog by id
def update(id: int, request: schemas.Blog, db : Session = Depends(get_db),current_user: schemas.User = Depends(get_current_user)):
    return blog.update(id, request, db)

# Path operation to get a blog by id
@router.get('/{id}', status_code=status.HTTP_200_OK, response_model=schemas.ShowBlog) # Path operation to get a blog by id
def show(id: int, db : Session = Depends(get_db),current_user: schemas.User = Depends(get_current_user)):
    return blog.show(id, db)


