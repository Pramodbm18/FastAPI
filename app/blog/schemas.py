from typing import Optional, List
from pydantic import BaseModel

# Define a Pydantic model for a blog post
class BlogBase(BaseModel): # Create a class Blog that inherits from BaseModel
    title: str
    body: str
    published: bool

class Blog(BlogBase):
       class Config():
        from_attributes = True

class User(BaseModel):
    name: str
    email: str
    password: str

class ShowUser(BaseModel):
    name: str
    email: str
    blogs :list[Blog] = [] # A list of blogs associated with the user, initialized as an empty list
    class Config():
        from_attributes = True
    
class ShowBlog(Blog):
    id: int
    creator: ShowUser
    class Config():
        from_attributes = True

class Login(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

