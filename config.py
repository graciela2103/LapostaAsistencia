import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Clave para sesiones, seguridad, formularios 
    SECRET_KEY = "laposta-super-secret-key"

    # Conexión a MySQL 
    SQLALCHEMY_DATABASE_URI = "mysql+mysqlconnector://root:LunaYyaki980318@localhost:3307/laposta"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Dirección del servidor en la red local (para generar los QR)
    BASE_URL = "http://192.168.100.14:5000"
