import matplotlib.pyplot as plt
from scripts.predict import SegmentExtractor
import cv2
from pathlib import Path

def visualize_results():
    # Configuration
    BASE_DIR = Path(__file__).parent.parent
    MODEL_PATH = BASE_DIR / "models" / "segmentation_model" / "weights" / "best.pt"
    CLASS_OF_INTEREST = "reddictble"
    TEST_IMAGE = BASE_DIR / "data" / "test" / "images" /"000976.jpg"  
    
   
    extractor = SegmentExtractor(MODEL_PATH, CLASS_OF_INTEREST)
    
    # Extraire les segments
    results = extractor.extract_segments(TEST_IMAGE, "outputs/extracted_segments", save_images=False)
    
    if results is None:
        return
    
    # Préparer l'affichage
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # Image originale
    axes[0].imshow(cv2.cvtColor(results["original"], cv2.COLOR_BGR2RGB))
    axes[0].set_title("Image originale")
    axes[0].axis("off")
    
    # Masque
    axes[1].imshow(results["mask"], cmap="gray")
    axes[1].set_title("Masque de segmentation")
    axes[1].axis("off")
    
    # Image extraite
    axes[2].imshow(cv2.cvtColor(results["extracted"], cv2.COLOR_BGR2RGB))
    axes[2].set_title("Segment extrait")
    axes[2].axis("off")
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    visualize_results()