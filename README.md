# Student Management API with FastAPI

This project implements a simple Student Management API using FastAPI, SQLAlchemy ORM, and MySQL database. It provides standard CRUD (Create, Read, Update, Delete) operations for managing student records.

## Features

*   **View All Students**: Retrieve a list of all student records.
*   **View Student Details**: Retrieve details of a single student by ID.
*   **Add New Student**: Create a new student record.
*   **Update Student**: Modify an existing student's information by ID.
*   **Delete Student**: Remove a student record by ID.
*   **Database Integration**: Connects to MySQL using SQLAlchemy ORM.
*   **Project Structure**: Organized into `routers`, `services`, `models`, `schemas`, and `database` layers for clear separation of concerns.

## Project Structure

```
my_fastapi_project/
├── app/
│ ├── __init__.py
│ ├── database.py
│ ├── models/
│ │ └── student.py
│ ├── schemas/
│ │ └── student.py
│ ├── services/
│ │ └── student.py
│ └── routers/
│ └── student.py
└── main.py
└── README.md
```

## Prerequisites

Before running the application, ensure you have the following installed:

*   Python 3.8+
*   pip (Python package installer)
*   MySQL Server running

## Setup and Installation

1.  **Clone the repository (or create the files manually):**
    ```bash
    # Assuming you have the files in a directory named my_fastapi_project
    cd my_fastapi_project
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install fastapi uvicorn sqlalchemy pymysql pydantic
    ```
    *   `pymysql` is used as the MySQL connector for SQLAlchemy.

4.  **Configure MySQL Database:**
    *   Ensure your MySQL server is running.
    *   Create a database, e.g., `student_db`.
    *   Update the `SQLALCHEMY_DATABASE_URL` in `app/database.py` with your MySQL credentials and database name.
        ```python
        # Example in app/database.py
        SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student_db"
        ```
        Replace `user`, `password`, `host`, and `student_db` with your actual MySQL settings.

5.  **Initialize Database Tables:**
    The `main.py` file includes `Base.metadata.create_all(bind=engine)` which will automatically create the `students` table in your configured MySQL database if it doesn't already exist when the application starts.

6.  **Run the Application:**
    Navigate to the root directory of your project (`my_fastapi_project/`) and run:
    ```bash
    uvicorn main:app --reload
    ```
    The `--reload` flag will automatically restart the server on code changes.

## API Documentation

Once the server is running, you can access the interactive API documentation (Swagger UI) at:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Or the ReDoc documentation at:
[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

You can test all the defined endpoints directly from these interfaces.
