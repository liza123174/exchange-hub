"""Application entry point for Campus Exchange Hub."""

import os

from flask import Flask, redirect, render_template, request, send_from_directory, url_for

from config import Config
from models import Item, db


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.config["UPLOAD_FOLDER"] = os.path.join(app.root_path, "uploads")

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)

    @app.route("/")
    def index():
        items = Item.query.order_by(Item.created_at.desc()).all()
        return render_template("index.html", items=items)

    @app.route("/add-item", methods=["GET", "POST"])
    def add_item():
        if request.method == "POST":
            seller_name = request.form.get("seller_name", "").strip()
            contact_number = request.form.get("contact_number", "").strip()
            item_title = request.form.get("item_title", "").strip()
            description = request.form.get("description", "").strip()
            price = request.form.get("price", "").strip()
            image_file = request.files.get("image")

            if not all([seller_name, contact_number, item_title, description, price]):
                return render_template("add_item.html", error="Please fill in all required fields."), 400

            image_filename = None
            if image_file and image_file.filename:
                image_filename = image_file.filename
                image_file.save(os.path.join(app.config["UPLOAD_FOLDER"], image_filename))

            item = Item(
                seller_name=seller_name,
                contact_number=contact_number,
                item_title=item_title,
                description=description,
                price=float(price),
                image_filename=image_filename,
            )
            db.session.add(item)
            db.session.commit()

            return redirect(url_for("index"))

        return render_template("add_item.html")

    @app.route("/items/<int:item_id>")
    def item_details(item_id):
        item = Item.query.get_or_404(item_id)
        return render_template("item_details.html", item=item)

    @app.route("/items/<int:item_id>/delete", methods=["POST"])
    def delete_item(item_id):
        item = Item.query.get_or_404(item_id)

        if item.image_filename:
            image_path = os.path.join(app.config["UPLOAD_FOLDER"], item.image_filename)
            if os.path.exists(image_path):
                os.remove(image_path)

        db.session.delete(item)
        db.session.commit()

        return redirect(url_for("index"))

    @app.route("/uploads/<filename>")
    def serve_upload(filename):
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

    with app.app_context():
        db.create_all()

    return app


app = create_app()
application = app


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
