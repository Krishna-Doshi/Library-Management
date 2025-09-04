import os 

class BaseConfig:
    SECRET_KEY = os.environ.get("SECRET_KEY", "a_default_secret_key")
    JSON_SORT_KEYS = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevConfig(BaseConfig):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://libraryuser:root@db:3306/library_mgmt"


class ProdConfig(BaseConfig):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")  # for deployment
