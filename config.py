import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file into environment variables


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY")
    # A relative SQLite path is placed inside the instance/ folder
    SQLALCHEMY_DATABASE_URI = "sqlite:///spendwise.db"
