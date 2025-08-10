import os
import numpy as np
import cv2
from PIL import Image

def convert_to_color(image):
    """
    Convertit une image en niveaux de gris en image couleur (RGB).
    
    Args:
        image (PIL.Image or numpy.ndarray): Image en niveaux de gris à convertir.
    
    Returns:
        PIL.Image: Image en couleur (RGB).
    """
    if isinstance(image, np.ndarray):
        # Si l'image est un tableau numpy (OpenCV)
        color_image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        return Image.fromarray(cv2.cvtColor(color_image, cv2.COLOR_BGR2RGB))
    else:
        # Si l'image est chargée avec PIL
        return image.convert("RGB")

def process_folder(input_folder, output_folder):
    """
    Traite toutes les images d'un dossier et les convertit en couleur (RGB).
    
    Args:
        input_folder (str): Chemin vers le dossier d'entrée.
        output_folder (str): Chemin vers le dossier de sortie.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    supported_extensions = ('.jpg', '.jpeg', '.png', '.bmp')
    
    for filename in os.listdir(input_folder):
        if filename.lower().endswith(supported_extensions):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, filename)
            
            # Option 1: Chargement avec OpenCV en niveaux de gris
            image = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
            if image is None:
                print(f"Erreur: Impossible de charger {filename}. Vérifiez le format.")
                continue
            
            # Conversion en couleur
            color_image = convert_to_color(image)
            
            # Sauvegarde
            color_image.save(output_path)
            print(f"Image traitée: {filename} -> {output_path}")

if __name__ == "__main__":
    # Paramètres
    INPUT_FOLDER = "../data_processed/AmericanFoursquareArchitecture"  # Dossier contenant les images en niveaux de gris
    OUTPUT_FOLDER = "AmericanFoursquareArchitecture_color"  # Dossier de sortie pour les images en couleur
    
    # Traitement
    print(f"Début de la conversion en couleur des images dans {INPUT_FOLDER}...")
    process_folder(INPUT_FOLDER, OUTPUT_FOLDER)
    print("Conversion terminée !")