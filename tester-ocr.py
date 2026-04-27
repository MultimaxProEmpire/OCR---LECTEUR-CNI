import pytesseract
from PIL import Image
from rapidfuzz import fuzz

# ========= CONFIG =========
recto_path = "recto.jpeg"   # ton image recto
verso_path = "verso.jpeg"   # ton image verso

nom_attendu = "EL HADJI DAOUDA"
prenom_attendu = "THIAM"
date_attendue = "26/06/2001"
nin_attendu = "1770200101432"

# ========= OUTILS =========
def match(mot, texte, seuil=70):
    return fuzz.partial_ratio(mot.lower(), texte.lower()) > seuil

def lire_image(path):
    try:
        return Image.open(path)
    except Exception as e:
        print("Erreur chargement image :", e)
        return None

def extraire_texte(img):
    texte = pytesseract.image_to_string(img)
    return texte.lower()

def est_recto(texte):
    return (
        match("nom", texte) and
        match("prenom", texte) and
        match("naissance", texte)
    )

def est_verso(texte):
    return (
        match("nin", texte) 
    )

# ========= TEST =========
def tester_image(path, type_image):
    img = lire_image(path)
    if not img:
        print("❌ Image non chargée")
        return ""

    texte = extraire_texte(img)

    print(f"\n===== {type_image.upper()} =====")
    print(texte)

    if type_image == "recto":
        print("➡️ Est recto ?", est_recto(texte))
    else:
        print("➡️ Est verso ?", est_verso(texte))

    return texte

# ========= EXECUTION =========
texte_recto = tester_image(recto_path, "recto")
texte_verso = tester_image(verso_path, "verso")

# ========= VERIFICATION =========
print("\n===== VERIFICATION =====")

print("Nom :", match(nom_attendu, texte_recto))
print("Prenom OK :", match(prenom_attendu, texte_recto))
print("Date OK :", match(date_attendue, texte_recto))
print("CNI OK :", match(nin_attendu, texte_verso))