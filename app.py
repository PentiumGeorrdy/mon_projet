from flask import Flask         # Crée l’app Flask
from config import Config       # Charge ta config personnalisée
from models import db, Photo        # Importe l’objet DB + le modèle Photo
from routes.photo_routes import photo_bp        # Importe toutes tes routes
import os                # Pour gérer les dossiers                      

def create_app():               # Factory pattern (méthode pro)
    app = Flask(__name__)       # Crée l’instance Flask
    app.config.from_object(Config)      # Charge SECRET_KEY, DB URI, etc.
    
    # Dossier pour les images
    app.config['UPLOAD_FOLDER'] = 'static/images'
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)     # Crée static/images si besoin
    
    # Initialisation
    db.init_app(app)        # Connecte SQLAlchemy à l’app
    
    # Enregistrement les routes du Blueprint
    app.register_blueprint(photo_bp)
    
    # Création des tables + données d'exemple
    with app.app_context():             # Entre dans le contexte Flask (obligatoire pour DB)
        db.create_all()                 # Crée les tables si elles n’existent pas
        if Photo.query.count() == 0:    # Si table vide, ajoute des exemples
            from datetime import date
            exemples = [                # Liste de 6 Photo()
                Photo(titre="Chargeur USB-C", image="chargeur.jpg", caption="Mon chargeur 65W"),
                Photo(titre="Power Bank", image="power.jpg", caption="Batterie externe"),
                Photo(titre="AirPods", image="air.jpg", caption="Écouteurs sans fil"),
                Photo(titre="MacBook", image="ordi.jpg", caption="Mon ordi portable"),
                Photo(titre="Parfum Dior", image="parfum.jpg", caption="Sauvage"),
                Photo(titre="Lunettes", image="glass.jpg", caption="Ray-Ban"),
            ]
            db.session.bulk_save_objects(exemples)
            db.session.commit()
    
    return app                          # Retourne l’app prête à être lancée

if __name__ == '__main__':              # Si tu lances directement ce fichier
    app = create_app()                  # Crée l’app
    app.run(debug=True)            # Démarre le serveur en mode debug