from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()       # Instance de la base de données

class Photo(db.Model):                      # Modèle = table MySQL "photo"
    id = db.Column(db.Integer, primary_key=True)        # Clé primaire auto-incrémentée
    titre = db.Column(db.String(200), nullable=False)       # Titre obligatoire
    date = db.Column(db.Date, default=date.today)       # Date du jour par défaut
    image = db.Column(db.String(100), nullable=False)       # Nom du fichier image
    caption = db.Column(db.String(300))         # Description (optionnelle)

    def __repr__(self):         # Pour debug
        return f"<Photo {self.titre}>"