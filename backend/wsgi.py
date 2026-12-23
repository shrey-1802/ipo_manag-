import os
from app import create_app
from app.extensions import db

app = create_app(os.getenv("FLASK_ENV", "production"))

with app.app_context():
    db.create_all()
