# FastAPI Product API (4-1 Attachment Task)

This repository contains a simple RESTful API built with **FastAPI**, **SQLAlchemy**, and **SQLite**. It was developed as part of a 4-1 Industrial Attachment task.

## Features

- Define a `Product` model containing `id`, `name`, and `price`.
- Database schema management and migrations using **Alembic**.
- Two API endpoints:
  - `POST /products`: Insert a new product into the database.
  - `GET /products`: Retrieve all products as a JSON response.

## Tech Stack

- Python 3
- FastAPI
- SQLAlchemy (ORM)
- Alembic (Database Migrations)
- Uvicorn (ASGI server)
- SQLite (Database)

## Setup Instructions

1. **Activate the virtual environment:**

   ```bash
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   ```

2. **Run database migrations to create the tables:**

   ```bash
   alembic upgrade head
   ```

3. **Start the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```

## API Documentation

Once the server is running, you can access the automatic interactive API documentation provided by FastAPI (Swagger UI) at:

- [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
