# FastAPI Product API (4-1 Attachment Task)

This repository contains a simple RESTful API built with **FastAPI**, **SQLAlchemy**, and **SQLite**. It was developed as part of a 4-1 Industrial Attachment task.

## Features

- **Full CRUD API:** Endpoints to Create, Read, Update, and Delete products.
- **Frontend UI:** A simple vanilla HTML/JS interface available at the base URL (`/`).
- **Data Validation:** Automatic validation of incoming data (e.g., price > 0, min/max lengths) using Pydantic.
- **Soft Deletes:** Deleting a product marks it as `is_deleted` instead of removing it from the database permanently.
- **Migrations:** Database schema management using **Alembic**.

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
