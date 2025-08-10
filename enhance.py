import cv2
import numpy as np
import os
from pathlib import Path

def process_image(input_path, output_path):
    """Transforme les pixels noirs en blanc dans une image"""
    # Charger l'image
    img = cv2.imread(input_path)
    if img is None:
        print(f"Erreur: Impossible de charger {input_path}")
        return False
    
    # Créer un masque pour les pixels noirs
    black_pixels = (img[:, :, 0] == 0) & (img[:, :, 1] == 0) & (img[:, :, 2] == 0)
    
    # Remplacer les pixels noirs par du blanc
    img[black_pixels] = [255, 255, 255]
    
    # Sauvegarder l'image modifiée
    cv2.imwrite(output_path, img)
    return True

def process_folder(input_folder="data", output_folder="output"):
    """
    Traite toutes les images du dossier data
    et sauvegarde les résultats dans output
    """
    # Créer le dossier de sortie s'il n'existe pas
    Path(output_folder).mkdir(parents=True, exist_ok=True)
    
    # Formats d'image supportés
    supported_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp')
    
    # Traiter chaque image
    processed_count = 0
    for file in os.listdir(input_folder):
        if file.lower().endswith(supported_extensions):
            input_path = os.path.join(input_folder, file)
            output_path = os.path.join(output_folder, file)
            
            if process_image(input_path, output_path):
                processed_count += 1
                print(f"Traité: {file}")
            else:
                print(f"Échec: {file}")
    
    print(f"\nTraitement terminé. {processed_count} images modifiées.")

if __name__ == "__main__":
    # Configuration des dossiers
    input_dir = "../outputs_1/InternationalStyle"   # Dossier source
    output_dir = "../outputs_2/InternationalStyle" # Dossier de destination
    
    # Lancer le traitement
    process_folder(input_dir, output_dir)