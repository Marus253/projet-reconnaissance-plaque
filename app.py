import os
from flask import Flask, request, render_template, url_for
from werkzeug.utils import secure_filename
from models.detection import detecter_plaque

app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Créer le dossier si nécessaire
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    plaques = []
    image_url = None

    if request.method == "POST":
        if "file" not in request.files:
            return "Aucun fichier sélectionné"
        
        file = request.files["file"]
        if file.filename == "":
            return "Fichier invalide"

        # Sauvegarder l'image uploadée
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        # Détection de la plaque
        plaques = detecter_plaque(filepath)
        image_url = url_for("static", filename=f"uploads/{filename}")

    return render_template("index.html", image=image_url, plaques=plaques)

if __name__== "__main__":
    app.run(debug=True)