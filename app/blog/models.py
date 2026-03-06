from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from blog.database import Base
from sqlalchemy.orm import relationship

# Create a Blog model that inherits from Base
class Blog(Base):
    __tablename__ = 'blogs'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    body = Column(String)
    published = Column(Boolean)
    user_id = Column(Integer, ForeignKey('users.id')) # Foreign key to associate a blog with a user

    creator = relationship('User', back_populates='blogs') # Establish a relationship between Blog and User models

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)

    blogs = relationship('Blog', back_populates='creator') # Establish a relationship between User and Blog models
