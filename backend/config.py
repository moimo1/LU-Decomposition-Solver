import os

class Config:
    SECRET_KEY = os.environ.get('SECRET') 
    DEBUG = True