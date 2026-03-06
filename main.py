# FastAPI Tutorial - Query Parameters, Path Parameters and Request Body
# In this tutorial, we will learn about query parameters, path parameters and request body in FastAPI. We will also see how to use them in our API endpoints.
# Query Parameters
# Query parameters are the parameters that are passed in the URL after the question mark (?). They are used to filter the data that is returned by the API endpoint. For example, if we want to get all the published blogs from the database, we can use the following URL:

from fastapi import FastAPI # Import FastAPI class from fastapi module
from typing import Optional
from httpcore import request # Import request from httpcore module
from pydantic import BaseModel
# Instance of FastAPI
app = FastAPI() # Instance   
# Path operation Decorator
@app.get('/blog') # Decorator
# Path operation function
def index(limit=10,published: bool = True, sort: Optional[str] = None): # Function
    # only get 10 published blogs
    
    if published:
        return {'data':f'{limit} published blogs from the db'} # Path operation function
    else:
        return {'data':f'{limit}  blogs from the db'}
# Path operation with query parameters
@app.get('/blog/unpublished')
def unpublished():
    return{'data':'all unpublished blogs'}

# Path operation with path parameter
@app.get('/blog/{id}') # About
def show(id:int):
    # Fetch blog with id = id
    return {"data":id}
# Path operation with multiple path parameters
@app.get('/blog/{id}/comments')
def comments(id, limit=10):
    # fetch comments of blog with id = id
    return limit
    return {'data':{'1','2'}}
# Request body
class Blog(BaseModel): # Create a class Blog that inherits from BaseModel
    title: str
    body: str
    published: Optional[bool]
# Path operation with request body
@app.post('/blog')
def create_blog(blog: Blog):
    return {'data':f'blog is created with title {blog.title}'}
