
from fastapi import FastAPI
from.database import engine
from .routers import blog, user, authentication
from .import models

app = FastAPI() # Instance of FastAPI

models.Base.metadata.create_all(bind=engine) # Create the database tables

app.include_router(authentication.router) # Include the router for authentication operations
app.include_router(blog.router) # Include the router for blog operations
app.include_router(user.router) # Include the router for user operations
