from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from blog import database,schemas
from blog.repository import user


router = APIRouter(
    prefix='/user',
    tags = ['Users']
)
get_db = database.get_db

@router.post('/', response_model=schemas.ShowUser,status_code=status.HTTP_201_CREATED) # Path operation to create a user
def create_user(request: schemas.User, db : Session = Depends(get_db)):
    return user.create(request, db)
# Path operation to get a user by id
@router.get('/{id}', response_model=schemas.ShowUser, status_code=status.HTTP_200_OK) # Path operation to get a user by id
def get_user(id, db : Session = Depends(get_db)):
    return user.show(id, db)


