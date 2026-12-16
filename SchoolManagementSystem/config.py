import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

class Config:
    # Set SECRET_KEY in the .env file before running outside local testing.
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-this-secret-before-deployment")
    MONGODB_URI = os.environ.get("MONGODB_URI")
    MONGODB_DB = os.environ.get("MONGODB_DB", "school_management")
    SQLALCHEMY_DATABASE_URI = "sqlite:///cache.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
