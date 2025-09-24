from app import db
from flask_login import UserMixin

class Users(db.Model,  UserMixin):
    __tablename__ = "users"

    uid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    artist_name = db.Column(db.String(150), unique=True, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def __repr__(self):
        return f'{self.artist_name}'

    def get_id(self):
        return str(self.uid)


class Lyrics(db.Model):
    __tablename__ = "lyrics"

    song_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    song_name = db.Column(db.String(150), nullable=False)
    song_genre = db.Column(db.String(100), nullable=False)
    song_lyrics = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.uid'), nullable=False)
    song_artist = db.Column(db.String(150), nullable=False)
    date_created = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp())
    date_modified = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())
    song_mood = db.Column(db.String(100), nullable=True)

    def __repr__(self):
        return f'{self.song_name} by {self.song_artist}'
    
    def get_id(self):
        return str(self.song_id)