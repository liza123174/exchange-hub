"""Database models for Campus Exchange Hub."""

from datetime import datetime

from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class Item(db.Model):
    """A simple listing for an item being sold."""

    __tablename__ = "items"

    id = db.Column(db.Integer, primary_key=True)
    # Unique identifier for each item record.

    seller_name = db.Column(db.String(100), nullable=False)
    # Name of the person selling the item.

    contact_number = db.Column(db.String(20), nullable=False)
    # Seller's contact number for buyers.

    item_title = db.Column(db.String(150), nullable=False)
    # Short title describing the item.

    description = db.Column(db.Text, nullable=False)
    # Detailed description of the item.

    price = db.Column(db.Float, nullable=False)
    # Price of the item.

    image_filename = db.Column(db.String(255), nullable=True)
    # Name of the uploaded image file for the item.

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # Timestamp showing when the item was created.

    def __repr__(self):
        return f"<Item {self.item_title}>"
