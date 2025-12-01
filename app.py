from flask import Flask, render_template
from datetime import date, datetime
import locale

app = Flask(__name__)

# === CORRECTION : Ajoute ce filtre personnalisé ===
@app.template_filter('strftime')
def _jinja2_filter_strftime(date_obj, fmt='%d %B %Y'):
    if isinstance(date_obj, str) and date_obj == 'now':
        return datetime.now().strftime(fmt.replace('%Y', fmt))  # pour l'année courante
    return date_obj.strftime(fmt)

# Optionnel : mois en français (fonctionne sur Windows, Mac, Linux)
try:
    locale.setlocale(locale.LC_TIME, 'fr_FR.UTF-8')
except:
    try:
        locale.setlocale(locale.LC_TIME, 'french')
    except:
        pass  # si ça ne marche pas, on laisse en anglais

# === Tes données (inchangées) ===
posts = [
    {
        "titre": "Le Mont Blanc au lever du soleil",
        "date": date(2025, 8, 8),
        "image": "chargeur.png",
        "caption": "Août 2025 – Chamonix, France",
        "contenu": "Photo prise à 5h47 depuis l’Aiguille du Midi..."
    },
    {
        "titre": "Mon chat qui fait la sieste",
        "date": date(2025, 10, 15),
        "image": "power.png",
        "caption": "Octobre 2025 – Chez moi",
        "contenu": "Il dort 18h par jour. C’est officiellement son métier à temps plein. "
                   "Quand il se réveille, c’est uniquement pour manger ou juger mon existence."
    },
    {
        "titre": "Coucher de soleil à la plage",
        "date": date(2025, 7, 20),
        "image": "air.png",
        "caption": "Été 2025 – Côte d’Azur",
        "contenu": "Dernier soir de vacances. L’eau était encore chaude, le ciel complètement fou. "
                   "Parfait pour terminer l’été en beauté."
    },
    {
        "titre": "Le Mont Blanc au lever du soleil",
        "date": date(2025, 8, 8),
        "image": "laptop.png",
        "caption": "Août 2025 – Chamonix, France",
        "contenu": "Photo prise à 5h47 depuis l’Aiguille du Midi..."
    },
    {
        "titre": "Mon chat qui fait la sieste",
        "date": date(2025, 10, 15),
        "image": "multi.png",
        "caption": "Octobre 2025 – Chez moi",
        "contenu": "Il dort 18h par jour. C’est officiellement son métier à temps plein. "
                   "Quand il se réveille, c’est uniquement pour manger ou juger mon existence."
    },
    {
        "titre": "Coucher de soleil à la plage",
        "date": date(2025, 7, 20),
        "image": "ordi.png",
        "caption": "Été 2025 – Côte d’Azur",
        "contenu": "Dernier soir de vacances. L’eau était encore chaude, le ciel complètement fou. "
                   "Parfait pour terminer l’été en beauté."
    },
    {
        "titre": "Le Mont Blanc au lever du soleil",
        "date": date(2025, 8, 8),
        "image": "parfum.png",
        "caption": "Août 2025 – Chamonix, France",
        "contenu": "Photo prise à 5h47 depuis l’Aiguille du Midi..."
    },
    {
        "titre": "Mon chat qui fait la sieste",
        "date": date(2025, 10, 15),
        "image": "plaque.png",
        "caption": "Octobre 2025 – Chez moi",
        "contenu": "Il dort 18h par jour. C’est officiellement son métier à temps plein. "
                   "Quand il se réveille, c’est uniquement pour manger ou juger mon existence."
    },
    {
        "titre": "Coucher de soleil à la plage",
        "date": date(2025, 7, 20),
        "image": "glass.png",
        "caption": "Été 2025 – Côte d’Azur",
        "contenu": "Dernier soir de vacances. L’eau était encore chaude, le ciel complètement fou. "
                   "Parfait pour terminer l’été en beauté."
    }
    # ... tes autres posts
]

posts.sort(key=lambda x: x["date"], reverse=True)

@app.route('/')
def blog():
    return render_template('index.html', posts=posts, now=datetime.now())

if __name__ == '__main__':
    app.run(debug=True)