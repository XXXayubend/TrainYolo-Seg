import os
import cv2
import numpy as np
from PIL import Image

def resize_with_padding(image, target_size=(224, 224)):
    """
    Redimensionne une image en 224x224 pixels en conservant le ratio d'aspect et en ajoutant un padding si nécessaire.
    
    Args:
        image (PIL.Image or np.ndarray): Image à redimensionner.
        target_size (tuple): Taille cible (width, height).
    
    Returns:
        PIL.Image: Image redimensionnée avec padding.
    """
    if isinstance(image, np.ndarray):
        image = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    
    original_width, original_height = image.size
    target_width, target_height = target_size
    
    # Calcul du ratio de redimensionnement
    ratio = min(target_width / original_width, target_height / original_height)
    new_width = int(original_width * ratio)
    new_height = int(original_height * ratio)
    
    # Redimensionnement de l'image
    resized_image = image.resize((new_width, new_height), Image.LANCZOS)
    
    # Création d'une nouvelle image avec fond noir (ou blanc)
    padded_image = Image.new("RGB", (target_width, target_height), (0, 0, 0))  # Fond noir
    # padded_image = Image.new("RGB", (target_width, target_height), (255, 255, 255))  # Fond blanc
    
    # Positionnement de l'image redimensionnée au centre
    offset = ((target_width - new_width) // 2, (target_height - new_height) // 2)
    padded_image.paste(resized_image, offset)
    
    return padded_image

def process_folder(input_folder, output_folder, target_size=(224, 224)):
    """
    Traite toutes les images d'un dossier et les sauvegarde dans un nouveau dossier.
    
    Args:
        input_folder (str): Chemin vers le dossier d'entrée.
        output_folder (str): Chemin vers le dossier de sortie.
        target_size (tuple): Taille cible (width, height).
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    supported_extensions = ('.jpg', '.jpeg', '.png', '.bmp')
    
    for filename in os.listdir(input_folder):
        if filename.lower().endswith(supported_extensions):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, filename)
            
            # Chargement de l'image (avec OpenCV ou PIL)
            image = cv2.imread(input_path)
            if image is None:
                print(f"Erreur: Impossible de charger {filename}. Vérifiez le format.")
                continue
            
            # Redimensionnement avec padding
            resized_image = resize_with_padding(image, target_size)
            
            # Sauvegarde
            resized_image.save(output_path)
            print(f"Image traitée: {filename} -> {output_path}")

if __name__ == "__main__":
    # Paramètres
    INPUT_FOLDER = "../outputs_2/GothicArchitecture"  # Dossier contenant les images originales
    OUTPUT_FOLDER = "../outputs_3/GothicArchitecture"  # Dossier de sortie pour les images 224x224
    
    # Traitement
    print(f"Début du redimensionnement des images dans {INPUT_FOLDER}...")
    process_folder(INPUT_FOLDER, OUTPUT_FOLDER, target_size=(224, 224))
    print("Redimensionnement terminé !")