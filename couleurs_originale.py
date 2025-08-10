import os
import cv2
import numpy as np
from tqdm import tqdm

def is_gray_image(img):
    """Vérifie si une image est vraiment en niveaux de gris (1 canal ou 3 canaux identiques)."""
    if len(img.shape) == 2:
        return True  # 1 canal (vrai gris)
    elif len(img.shape) == 3:
        # Vérifie si tous les canaux sont identiques (RGB mais en réalité gris)
        return np.allclose(img[:, :, 0], img[:, :, 1]) and np.allclose(img[:, :, 0], img[:, :, 2])
    return False

def convert_gray_to_rgb(input_path, output_path):
    if not os.path.exists(output_path):
        os.makedirs(output_path)

    for root, dirs, files in os.walk(input_path):
        for file in tqdm(files, desc="Conversion des images"):
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                input_file_path = os.path.join(root, file)
                relative_path = os.path.relpath(root, input_path)
                output_dir = os.path.join(output_path, relative_path)

                if not os.path.exists(output_dir):
                    os.makedirs(output_dir)

                output_file_path = os.path.join(output_dir, file)

                # Lecture de l'image
                img = cv2.imread(input_file_path)

                # Vérification et conversion si nécessaire
                if is_gray_image(img):
                    if len(img.shape) == 2:
                        img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
                    else:  # Image "RGB" mais en réalité grise (canaux identiques)
                        img = cv2.cvtColor(img[:, :, 0], cv2.COLOR_GRAY2RGB)
                else:
                    # L'image est déjà en RGB valide (canaux différents), on la copie
                    pass

                cv2.imwrite(output_file_path, img)

if __name__ == "__main__":
    input_folder = "../data_processed/ArtArchitecture"  # À modifier
    output_folder = "../data/ArtArchitecture"  # À modifier

    print(f"Conversion des images de {input_folder} vers {output_folder}...")
    convert_gray_to_rgb(input_folder, output_folder)
    print("Conversion terminée !")