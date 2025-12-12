from flask import Flask         # Crée l’app Flask
from flask_login import LoginManager
from flask_migrate import Migrate
from config import Config       # Charge ta config personnalisée
from models import db, Photo, User        # Importe l’objet DB + le modèle Photo
from routes.photo_routes import photo_bp        # Importe toutes tes routes
from routes.auth_routes import auth_bp
import os                # Pour gérer les dossiers                    

def create_app():               # Factory pattern (méthode pro)
    app = Flask(__name__)       # Crée l’instance Flask
    app.config.from_object(Config)      # Charge SECRET_KEY, DB URI, etc.
    
    # Dossier pour les images
 
    app.config['UPLOAD_FOLDER'] = os.path.join(app.static_folder, 'images')
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)     # Crée static/images si besoin
    app.config['UPLOAD_FOLDER'] = os.path.join(app.static_folder, 'profil')
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)     # Crée static/profil si besoin
    
    # Initialisation
    db.init_app(app)        # Connecte SQLAlchemy à l’app
    migrate = Migrate(app, db)  
    
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Enregistrement les routes du Blueprint
    app.register_blueprint(photo_bp)
    app.register_blueprint(auth_bp)
    
    # Création des tables + données d'exemple
    with app.app_context():             # Entre dans le contexte Flask (obligatoire pour DB)
        db.create_all()                 # Crée les tables si elles n’existent pas
        
        # 1. On crée d’abord un utilisateur (obligatoire)
        if User.query.count() == 0:
            from werkzeug.security import generate_password_hash
            admin = User(
                username="admin",
                nom="Admin",
                prenom="Super",
                profil_picture="defaut.jpg"
            )
            admin.set_password("admin123")   # Hash du mot de passe
            db.session.add(admin)
            db.session.commit()
            print("Utilisateur admin créé")
        
        # 2. Ensuite, on crée des photos d’exemple
        if Photo.query.count() == 0:
            user = User.query.first()  # Récupère l'admin créé juste avant
            exemples = [
                Photo(titre="Chargeur USB-C", image="chargeur.png", caption="Mon chargeur 65W", user_id=user.id),
                Photo(titre="Power Bank",     image="power.png",    caption="Batterie externe", user_id=user.id),
                Photo(titre="AirPods",        image="air.png",      caption="Écouteurs sans fil", user_id=user.id),
                Photo(titre="MacBook",        image="ordi.png",     caption="Mon ordi portable", user_id=user.id),
                Photo(titre="Parfum Dior",    image="parfum.png",   caption="Sauvage", user_id=user.id),
                Photo(titre="Lunettes",       image="glass.png",    caption="Ray-Ban Wayfarer", user_id=user.id),
            ]
            db.session.bulk_save_objects(exemples)
            db.session.commit()
            print("6 photos insérées avec succès !")
    
    return app                          # Retourne l’app prête à être lancée

if __name__ == '__main__':              # Si tu lances directement ce fichier
    app = create_app()                  # Crée l’app
    app.run(debug=True)            # Démarre le serveur en mode debug