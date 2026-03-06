🚀 FastAPI Blog API

A high-performance RESTful API built using Python and FastAPI for managing blog posts.

This project demonstrates modern backend development, including API design, CRUD operations, data validation, and automatic API documentation.

📌 Features

✅ Create blog posts
✅ Retrieve all blog posts
✅ Update existing posts
✅ Delete blog posts
✅ Automatic API documentation
✅ Clean modular architecture
✅ Fast asynchronous backend

🛠 Tech Stack

| Technology | Description                    |
| ---------- | ------------------------------ |
| Python     | Programming language           |
| FastAPI    | High-performance API framework |
| SQLite     | Lightweight database           |
| Uvicorn    | ASGI server                    |
| Pydantic   | Data validation                |

📂 Project Structure

FastAPI
│
├── blog
│   ├── __init__.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── router.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md

⚙️ Installation

1️⃣ Clone the Repository
git clone https://github.com/Pramodbm18/FastAPI.git

2️⃣ Navigate to Project Folder
cd FastAPI

3️⃣ Create Virtual Environment
python -m venv blog-env

4️⃣ Activate Virtual Environment
Windows
blog-env\Scripts\activate

Mac / Linux
source blog-env/bin/activate

5️⃣ Install Dependencies
pip install -r requirements.txt

▶️ Run the Application

Start the API server using:
uvicorn main:app --reload

Server runs at:
http://127.0.0.1:8000

📄 API Documentation

FastAPI automatically generates interactive API docs.
Swagger UI
http://127.0.0.1:8000/docs

ReDoc
http://127.0.0.1:8000/redoc

These interfaces allow developers to test APIs directly from the browser.

📡 API Endpoints

| Method | Endpoint   | Description        |
| ------ | ---------- | ------------------ |
| GET    | /blog      | Get all blog posts |
| GET    | /blog/{id} | Get blog by ID     |
| POST   | /blog      | Create new blog    |
| PUT    | /blog/{id} | Update blog        |
| DELETE | /blog/{id} | Delete blog        |

📊 Example JSON Response

{
  "id": 1,
  "title": "FastAPI Tutorial",
  "body": "FastAPI is a modern web framework for building APIs with Python."
}

🎯 What I Learned

✔ REST API design
✔ Backend development using FastAPI
✔ Data validation with Pydantic
✔ API documentation using Swagger
✔ Python backend project structure

🧑‍💻 Author

Pramod M

Python Developer | Backend Enthusiast

GitHub
https://github.com/Pramodbm18

⭐ Support

If you like this project, please consider giving it a star ⭐ on GitHub.

🔮 Future Improvements

JWT Authentication
PostgreSQL database integration
Docker containerization
Deployment on cloud platforms
User authentication and authorization

