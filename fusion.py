from PIL import Image
import os

def fusionner_images(image1_path, image2_path, output_path, mode='horizontal', espace=20):
    """
    Fusionne deux images horizontalement ou verticalement avec un espace entre elles et sauvegarde le résultat.
    Les images sont redimensionnées à la même taille (la plus petite des deux).
    Args:
        image1_path (str): Chemin de la première image.
        image2_path (str): Chemin de la deuxième image.
        output_path (str): Chemin de l'image fusionnée en sortie.
        mode (str): 'horizontal' ou 'vertical' pour la fusion.
        espace (int): Espace (en pixels) entre les deux images.
    """
    # Ouvrir les images
    image1 = Image.open(image1_path)
    image2 = Image.open(image2_path)

    # Déterminer la taille commune (la plus petite)
    min_width = min(image1.width, image2.width)
    min_height = min(image1.height, image2.height)
    image1 = image1.resize((min_width, min_height), Image.Resampling.LANCZOS)
    image2 = image2.resize((min_width, min_height), Image.Resampling.LANCZOS)

    if mode == 'horizontal':
        largeur = image1.width + image2.width + espace
        hauteur = image1.height
        nouvelle_image = Image.new('RGB', (largeur, hauteur), (255, 255, 255))
        nouvelle_image.paste(image1, (0, 0))
        nouvelle_image.paste(image2, (image1.width + espace, 0))
    elif mode == 'vertical':
        largeur = image1.width
        hauteur = image1.height + image2.height + espace
        nouvelle_image = Image.new('RGB', (largeur, hauteur), (255, 255, 255))
        nouvelle_image.paste(image1, (0, 0))
        nouvelle_image.paste(image2, (0, image1.height + espace))
    else:
        raise ValueError("Mode non reconnu. Utiliser 'horizontal' ou 'vertical'")

    nouvelle_image.save(output_path)
    print(f"Image fusionnée sauvegardée sous: {output_path}")

def fusionner_images_dans_sous_dossier(sous_dossier, nom_image1, nom_image2, nom_sortie, mode='horizontal'):
    """
    Fusionne deux images dans un sous-dossier et sauvegarde le résultat dans le même sous-dossier.
    
    Args:
        sous_dossier (str): Chemin du sous-dossier.
        nom_image1 (str): Nom de la première image.
        nom_image2 (str): Nom de la deuxième image.
        nom_sortie (str): Nom de l'image fusionnée en sortie.
        mode (str): 'horizontal' ou 'vertical' pour la fusion.
    """
    # Construire les chemins complets
    chemin_image1 = os.path.join(sous_dossier, nom_image1)
    chemin_image2 = os.path.join(sous_dossier, nom_image2)
    chemin_sortie = os.path.join(sous_dossier, nom_sortie)
    
    # Vérifier que les fichiers existent
    if not os.path.exists(chemin_image1):
        raise FileNotFoundError(f"Fichier introuvable: {chemin_image1}")
    if not os.path.exists(chemin_image2):
        raise FileNotFoundError(f"Fichier introuvable: {chemin_image2}")
    
    # Fusionner les images
    fusionner_images(chemin_image1, chemin_image2, chemin_sortie, mode)

def fusionner_automatiquement_rapport_pic(dossier_base="../rapport_pic", nom_sortie="fusion.png", mode='horizontal', espace=20):
    """
    Parcourt chaque sous-dossier de dossier_base, fusionne les deux images présentes et sauvegarde le résultat.
    """
    for sous_dossier in os.listdir(dossier_base):
        chemin_sous_dossier = os.path.join(dossier_base, sous_dossier)
        if os.path.isdir(chemin_sous_dossier):
            images = [f for f in os.listdir(chemin_sous_dossier) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
            if len(images) == 2:
                image1, image2 = images
                chemin_image1 = os.path.join(chemin_sous_dossier, image1)
                chemin_image2 = os.path.join(chemin_sous_dossier, image2)
                chemin_sortie = os.path.join(chemin_sous_dossier, nom_sortie)
                try:
                    fusionner_images(chemin_image1, chemin_image2, chemin_sortie, mode=mode, espace=espace)
                except Exception as e:
                    print(f"Erreur dans {chemin_sous_dossier}: {e}")
            else:
                print(f"Le sous-dossier {chemin_sous_dossier} ne contient pas exactement 2 images.")

if __name__ == "__main__":
    # Pour traiter automatiquement tous les sous-dossiers de rapport_pic
    fusionner_automatiquement_rapport_pic(dossier_base="../rapport_pic", nom_sortie="fusion1.png", mode='horizontal', espace=20)