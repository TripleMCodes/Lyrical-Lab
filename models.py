from app import db
from flask_login import UserMixin

class Users(db.Model):
    __tablename__ = "users"

    uid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    artist_name = db.Column(db.String(150), unique=True, nullable=False)
    password =db.Column(db.String, nullable=False)

    def __repr__(self):
        return f'{self.artist_name}'

    def get_id(self):
        return str(self.uid)
