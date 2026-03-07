⚡ FastAPI Blog API
🚀 Python Backend API Project
<p align="center"> <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python"> <img src="https://img.shields.io/badge/FastAPI-Framework-green?logo=fastapi"> <img src="https://img.shields.io/badge/Database-SQLite-orange"> <img src="https://img.shields.io/badge/Status-Learning%20Project-success"> <img src="https://img.shields.io/badge/License-MIT-yellow"> </p>
📌 About the Project
 
This project is a REST API built using FastAPI and Python.
It demonstrates how to create a backend API with authentication, database integration, and CRUD operations.

The goal of this project is to learn modern Python backend development using FastAPI.

The API allows users to:

Create blog posts

View blog posts

Update blog posts

Delete blog posts

Authenticate users

FastAPI provides high performance and automatic API documentation, making it one of the most popular frameworks for building Python APIs.

🚀 Features

✔ REST API using FastAPI
✔ CRUD operations for blog posts
✔ User authentication
✔ SQLite database integration
✔ Automatic API documentation (Swagger UI)
✔ Modular project structure

🛠 Tech Stack
Technology	Purpose
Python	Programming Language
FastAPI	Backend Framework
SQLite	Database
SQLAlchemy	ORM
Pydantic	Data Validation
Uvicorn	ASGI Server
📂 Project Structure
FastAPI/
│
├── blog/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── repository/
│   │    └── blog.py
│   ├── routers/
│   │    ├── blog.py
│   │    └── user.py
│   └── hashing.py
│
├── main.py
├── requirements.txt
└── README.md
🍀 Getting Started
1️⃣ Clone the Repository
git clone https://github.com/Pramodbm18/FastAPI.git
cd FastAPI
2️⃣ Create Virtual Environment
python -m venv blog-env

Activate environment

Windows

blog-env\Scripts\activate

Linux / Mac

source blog-env/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
▶️ Run the Server
uvicorn main:app --reload

Server will run at

http://127.0.0.1:8000
📚 API Documentation

FastAPI automatically generates documentation.

Swagger UI

http://127.0.0.1:8000/docs

ReDoc

http://127.0.0.1:8000/redoc
🎯 Learning Objectives

This project demonstrates:

✔ FastAPI fundamentals
✔ REST API design
✔ Database integration
✔ Authentication implementation
✔ Backend project structure

👨‍💻 Author

Pramod B M

GitHub
https://github.com/Pramodbm18

LinkedIn
https://www.linkedin.com/in/pramodbm7090

⭐ Support

If you find this project useful:

⭐ Star the repository
🍴 Fork the project
📢 Share with others

💡 This project is part of my journey learning Python backend development.
