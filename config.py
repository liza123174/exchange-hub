"""Configuration settings for Campus Exchange Hub."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = "dev-secret-key"
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{BASE_DIR / 'instance' / 'campus_exchange.db'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
