import os
from ultralytics import YOLO


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
YAML_PATH = os.path.join(DATA_DIR, 'data.yaml')


def main():
    print(f"Chemin absolu du YAML: {YAML_PATH}")
    print(f"Contenu du dossier data: {os.listdir(DATA_DIR)}")

    if not os.path.exists(YAML_PATH):
        raise FileNotFoundError(f"Fichier YAML introuvable à: {YAML_PATH}")

    # train a YOLOv8 segmentation model
    model = YOLO('yolov8n-seg.pt')
    model.train(
        data=YAML_PATH,
        task='segment',
        single_cls=False,
        epochs=100,
        imgsz=640,
        batch=4,
        name='mon_modele_seg_01'
    )

if __name__ == "__main__":
    main()

