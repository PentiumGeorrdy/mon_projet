import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'ma_cle_secrete_2025'  # Clé secrète pour sessions/flash
    SQLALCHEMY_TRACK_MODIFICATIONS = False          # Désactive un warning inutile
    
    # MySQL (change root et mot de passe si besoin)
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:@localhost/galerie'     # Connexion MySQL locale