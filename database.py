from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# Configure your MySQL database connection string
# Format: "mysql+pymysql://user:password@host:port/dbname"
# Replace with your actual database credentials
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student_db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_pre_ping=True # Ensures connection is alive
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
