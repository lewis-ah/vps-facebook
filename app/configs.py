import os
from dotenv import load_dotenv

load_dotenv()

class Config():
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
    SQLALCHEMY_DATABASE_URI = os.getenv("DB_URI", "sqlite:///facebook_auth.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevConf(Config):
    SECRET_KEY = "dev-secret-key-change-in-production"
    SQLALCHEMY_DATABASE_URI = "sqlite:///facebook_auth.db"

class ProdConf(Config):
    SECRET_KEY = os.getenv('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = os.getenv('DB_URI')


