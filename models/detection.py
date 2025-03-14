import cv2
import pytesseract

def detecter_plaque(image_path):
    # Charger l'image
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Appliquer un flou pour réduire le bruit
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Détection des contours
    edges = cv2.Canny(blurred, 50, 150)
    contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    plaques = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        # Filtrer les contours pour ne garder que ceux qui ressemblent à une plaque
        if w / h > 2 and w > 100:
            plaque = gray[y:y+h, x:x+w]
            # Utiliser Tesseract pour extraire le texte
            texte = pytesseract.image_to_string(plaque, config="--psm 8")
            if texte.strip():
                plaques.append(texte.strip())

    return plaques if plaques else ["Aucune plaque détectée"]