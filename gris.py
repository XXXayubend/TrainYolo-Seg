import os
import numpy as np
import cv2
from PIL import Image

def convert_to_grayscale(image):
    """
    Convertit une image en niveaux de gris.
    
    Args:
        image (PIL.Image or numpy.ndarray): Image à convertir.
    
    Returns:
        PIL.Image: Image en niveaux de gris.
    """
    if isinstance(image, np.ndarray):
        # Si l'image est chargée avec OpenCV (BGR)
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return Image.fromarray(gray_image)
    else:
        # Si l'image est chargée avec PIL (RGB)
        return image.convert("L")

def process_folder(input_folder, output_folder):
    """
    Traite toutes les images d'un dossier et les convertit en niveaux de gris.
    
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
            
            # Option 1: Chargement avec OpenCV
            image = cv2.imread(input_path)
            if image is None:
                print(f"Erreur: Impossible de charger {filename}. Vérifiez le format.")
                continue
            
            # Conversion en niveaux de gris
            gray_image = convert_to_grayscale(image)
            
            # Sauvegarde
            gray_image.save(output_path)
            print(f"Image traitée: {filename} -> {output_path}")

if __name__ == "__main__":
    # Paramètres
    INPUT_FOLDER = "../outputs/GeorgianArchitecture"  # Dossier contenant les images originales
    OUTPUT_FOLDER = "GeorgianArchitecture"  # Dossier de sortie pour les images en gris
    
    # Traitement
    print(f"Début de la conversion en niveaux de gris des images dans {INPUT_FOLDER}...")
    process_folder(INPUT_FOLDER, OUTPUT_FOLDER)
    print("Conversion terminée !")