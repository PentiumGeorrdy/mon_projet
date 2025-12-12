from flask import Blueprint, render_template, request, redirect, url_for, jsonify, current_app
from flask_login import login_required, current_user
from models import db, Photo
from werkzeug.utils import secure_filename
import os
from sqlalchemy.orm import joinedload

photo_bp = Blueprint('photo', __name__)

@photo_bp.route('/')                       # Blueprint nommé "photo" 
def index():                                # Page d’accueil
    #Chargement des utilisateurs avec leurs photos
    photos = Photo.query.options(joinedload(Photo.auteur)).order_by(Photo.date.desc()).all()
    return render_template('index.html', posts=photos)

@photo_bp.route('/ajouter', methods=['GET', 'POST'])
@login_required
def ajouter():
    if request.method == 'POST':
        titre = request.form['titre']
        caption = request.form.get('caption', '')
        user_id = request.form.get('user_id')  
        fichier = request.files['image']
        
        if fichier and fichier.filename:
            nom = secure_filename(fichier.filename) # Sécurise le nom de fichier
            chemin = os.path.join(current_app.config['UPLOAD_FOLDER'], nom)
            fichier.save(chemin)                                # Sauvegarde dans static/images
            
            nouvelle = Photo(titre=titre, caption=caption,user_id=current_user.id, image=nom)
            db.session.add(nouvelle)
            db.session.commit()
            
        return redirect(url_for('photo.index'))     # Redirection avec prefixe Blueprint
    
    return render_template('ajouter.html')

@photo_bp.route('/supprimer/<int:photo_id>', methods=['GET', 'POST'])
def supprimer(photo_id):
    photo = Photo.query.get_or_404(photo_id)        # 404 si pas trouvé
    
    # Supprime le fichier
    try:
        os.remove(os.path.join(current_app.config['UPLOAD_FOLDER'], photo.image))
    except:
        pass
    
    db.session.delete(photo)
    db.session.commit()
    
    if request.args.get('ajax'):        # Si appel AJAX → JSON
        return jsonify({'status': 'success'})
    
    return redirect(url_for('photo.index'))

@photo_bp.route('/mes-articles')
@login_required
def mes_articles():
    photos = Photo.query.filter_by(user_id=current_user.id).order_by(Photo.date.desc()).all()
    return render_template('mes_articles.html', posts=photos)