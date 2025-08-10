import cv2
import numpy as np
from ultralytics import YOLO
import os
from pathlib import Path
import matplotlib.pyplot as plt

class SegmentExtractor:
    def __init__(self, model_path, class_of_interest="reddictble"):
        self.model = YOLO(model_path)
        self.class_of_interest = class_of_interest
        self.class_id = None  
        
    def get_class_id(self, results):
        """Trouve l'ID de la classe d'intérêt"""
        for box in results[0].boxes:
            cls = int(box.cls)
            name = self.model.names[cls]
            if name == self.class_of_interest:
                return cls
        return None
    
    def extract_segments(self, image_path, output_dir, save_images=True):
        """Extrait les segments de la classe d'intérêt"""
        # Créer le dossier de sortie
        os.makedirs(output_dir, exist_ok=True)
        
        # Charger l'image
        image = cv2.imread(image_path)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Prédiction
        results = self.model(image)
        
        # Trouver l'ID de la classe si pas déjà fait
        if self.class_id is None:
            self.class_id = self.get_class_id(results)
            if self.class_id is None:
                print(f"Classe '{self.class_of_interest}' non trouvée dans les prédictions")
                return None
        
        # Créer un masque vide
        combined_mask = np.zeros(image.shape[:2], dtype=np.uint8)
        
        # Traiter chaque masque
        if results[0].masks is not None:
            for i, box in enumerate(results[0].boxes):
                if int(box.cls) == self.class_id:
                    mask = results[0].masks[i].data[0].cpu().numpy()
                    combined_mask = np.maximum(combined_mask, (mask *255).astype(np.uint8))         
        
        # Appliquer le masque
        masked_image = cv2.bitwise_and(image, image, mask=combined_mask)
        
        # Sauvegarder les résultats
        base_name = os.path.basename(image_path).split('.')[0]
        
        if save_images:
            # # Image originale avec masque
            # results[0].save(filename=os.path.join(output_dir, f"{base_name}_pred.jpg"))
            
            # # Masque seul
            # cv2.imwrite(os.path.join(output_dir, f"{base_name}_mask.png"), combined_mask)
            
            # Image masquée
            cv2.imwrite(os.path.join(output_dir, f"{base_name}_extracted.png"), masked_image)
        
        return {
            "original": image,
            "mask": combined_mask,
            "extracted": masked_image,
            "results": results
        }

if __name__ == "__main__":
    # Configuration
    BASE_DIR = Path(__file__).parent.parent 
    MODEL_PATH = BASE_DIR / "scripts" / "runs" / "segment" / "mon_modele_seg" / "weights" / "bestO.pt"
    CLASS_OF_INTEREST = "reddictble" 
    IMAGE_DIR = BASE_DIR / "outputs" / "InternationalStyle" 
    OUTPUT_DIR = BASE_DIR / "outputs_1" / "InternationalStyle"
    
    # Initialiser l'extracteur
    extractor = SegmentExtractor(MODEL_PATH, CLASS_OF_INTEREST)
    
    # Traiter toutes les images du dossier test
    import glob
    for img_path in glob.glob(os.path.join(IMAGE_DIR, "*.jpg")):
        print(f"Traitement de {img_path}...")
        extractor.extract_segments(img_path, OUTPUT_DIR)
    
    print(f"Extraction terminée. Résultats sauvegardés dans {OUTPUT_DIR}")