from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import date

db = SQLAlchemy()       # Instance de la base de données

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    # CORRECTION : backref + cascade
    photos = db.relationship('Photo', backref='auteur', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<User {self.username}>"
class Photo(db.Model):                      # Modèle = table MySQL "photo"
    id = db.Column(db.Integer, primary_key=True)        # Clé primaire auto-incrémentée
    titre = db.Column(db.String(200), nullable=False)       # Titre obligatoire
    date = db.Column(db.Date, default=date.today)       # Date du jour par défaut
    image = db.Column(db.String(100), nullable=False)       # Nom du fichier image
    caption = db.Column(db.String(300))         # Description (optionnelle)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):         # Pour debug
        return f"<Photo {self.titre}>"