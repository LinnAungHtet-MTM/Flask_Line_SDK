from datetime import datetime
from app.extension import db


class LineUser(db.Model):
    __tablename__ = "line_users"

    id = db.Column(db.Integer, primary_key=True)
    line_user_id = db.Column(db.String(50), unique=True, nullable=False)
    display_name = db.Column(db.String(100))
    picture_url = db.Column(db.String(255))
    status_message = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
