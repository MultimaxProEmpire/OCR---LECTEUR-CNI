import pandas as pd
import pytesseract
from PIL import Image
import requests
from io import BytesIO
from rapidfuzz import fuzz

# Charger fichier Excel
df = pd.read_excel("feuille.xlsx")
# Colonnes
col_recto = "Photo du recto de la CNI_URL"
col_verso = "Photo du verso de la CNI_URL"

# Compteurs
correct = 0
incorrect = 0

def match(mot, texte, seuil=70):
    return fuzz.partial_ratio(mot, texte) > seuil

def lire_image_depuis_url(url):
    try:
        response = requests.get(url)
        img = Image.open(BytesIO(response.content))
        return img
    except:
        return None

def extraire_texte(img):
    return pytesseract.image_to_string(img).lower()

def est_recto(texte):
    return (match("nom", texte) and match("prénom", texte) and match("date de naissance", texte))

def est_verso(texte):
    return (match("nin", texte))

# Parcours
for i, row in df.iterrows():

    nom_excel = str(row["Nom"]).lower()
    prenom_excel = str(row["Prenom"]).lower()
    cni_excel = str(row["CNI"]).lower()
    date_excel = str(row["Date_Naissance"]).lower()
    
    print("Ligne :", i+1, "Nom :", nom_excel, "Prenom :", prenom_excel, "Date :", date_excel, "CNI :", cni_excel)

    lien_recto = row[col_recto]
    lien_verso = row[col_verso]

    texte_recto = ""
    texte_verso = ""

    # Lire images
    if pd.notna(lien_recto):
        img = lire_image_depuis_url(lien_recto)
        if img:
            texte_recto = extraire_texte(img)
            print("ligne :",i+1,"texte recto :",texte_recto)

    if pd.notna(lien_verso):
        img = lire_image_depuis_url(lien_verso)
        if img:
            texte_verso = extraire_texte(img)
            print("ligne :",i+1,"texte verso :",texte_recto)

    # Détection recto/verso
    recto_ok = est_recto(texte_recto)
    verso_ok = est_verso(texte_verso)

    # Vérification contenu
    verif_nom = nom_excel in texte_recto
    verif_prenom = prenom_excel in texte_recto
    verif_date = date_excel in texte_recto
    verif_cni = cni_excel in texte_verso

    if recto_ok and verso_ok and verif_nom and verif_prenom and verif_date and verif_cni:
        correct += 1
        print(f"Ligne {i+1} ✅ CORRECT")
    else:
        incorrect += 1
        print(f"Ligne {i+1} ❌ INCORRECT")

# Résultat final
print("\n=== RESULTAT ===")
print(f"Correct : {correct}")
print(f"Incorrect : {incorrect}")