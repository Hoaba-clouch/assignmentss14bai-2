from fastapi import FastAPI
from app.routers import student
from app.database import Base, engine

# Create all tables defined in Base. This should be run once, e.g., on application startup.
# In a production environment, you might use Alembic for migrations instead.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    description="API for managing student records using FastAPI and MySQL.",
    version="1.0.0"
)

app.include_router(student.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Student Management API! Visit /docs for API documentation."}
