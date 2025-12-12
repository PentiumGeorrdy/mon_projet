from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User
from datetime import datetime
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
import os

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        nom = request.form['nom']
        prenom = request.form['prenom']
        password = request.form['password']
        if User.query.filter_by(username=username).first():
            flash('Utilisateur déjà existant')
            return redirect(url_for('auth.register'))
        
        #Photo de profil
        profil_pic = 'default.jpg'
        if 'profil_picture' in request.files:
            fichier = request.files['profil_picture']
            if fichier and fichier.filename:
                nom_fichier = secure_filename(fichier.filename)
                chemin = os.path.join(current_app.config['UPLOAD_FOLDER'].replace('images', 'profil'), nom_fichier)
                fichier.save(chemin)
                profil_pic = nom_fichier
                
        # Création utilisateur
        user = User(
            username=username,
            nom=nom,
            prenom=prenom,
            password_hash=generate_password_hash(password),
            profil_picture=profil_pic
        )
        db.session.add(user)
        db.session.commit()
        flash('Inscription réussie ! Connecte-toi')
        return redirect(url_for('auth.login'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password_hash, request.form['password']):
            user.derniere_connexion = datetime.utcnow()
            db.session.commit()
            login_user(user)
            return redirect(url_for('photo.index'))
        flash('Mauvais identifiants')
    return render_template('login.html')

@auth_bp.route('/profil')
@login_required
def profil():
    return render_template('profil.html', user=current_user)

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('photo.index'))