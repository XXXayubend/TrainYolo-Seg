# from ultralytics import YOLO
# import os

# def evaluate_model():
#     # Chemin vers le meilleur modèle
#     model_path = "scripts/runs/segment/mon_modele_seg3/weights/best.pt" 
    

#     # Charger le modèle
#     model = YOLO(model_path)
    
#     # Évaluation
#     metrics = model.val(
#         data="data/data.yaml",
#         split="val",
#         device="0"
#     )
    
#     print(f"mAP50-95: {metrics.box.map:.2f}")
#     print(f"mAP50: {metrics.box.map50:.2f}")
#     print(f"mAP75: {metrics.box.map75:.2f}")

# if __name__ == "__main__":
#     evaluate_model()

# from ultralytics import YOLO
# import os

# def evaluate_model():
#     # Correct path handling
#     model_path = os.path.normpath("scripts/runs/segment/mon_modele_seg3/weights/best.pt")
    
#     # Verify path exists
#     if not os.path.exists(model_path):
#         print(f"Error: Model not found at {model_path}")
#         print("Please check:")
#         print(f"1. The file 'best.pt' exists at that location")
#         print(f"2. The path is correct (current working dir: {os.getcwd()})")
#         return

#     # Load and evaluate
#     model = YOLO(model_path)
#     metrics = model.val(
#         data="data/data.yaml",
#         split="val",  # or "test"
#         device="0"    # "cpu" if no GPU
#     )
#     print(f"mAP50-95: {metrics.box.map:.2f}")
#     print(f"mAP50: {metrics.box.map50:.2f}")

# if __name__ == "__main__":
#     evaluate_model()

# from ultralytics import YOLO
# import os
# from pathlib import Path

# def evaluate_model():
#     # Chemin ABSOLU vers le modèle
#     base_dir = Path(__file__).parent.parent  # Remonte d'un niveau (scripts -> TrainYoloSegmentation)
#     model_path = base_dir / "runs" / "segment" / "mon_modele_seg3" / "weights" / "best.pt"
    
#     # Vérification du chemin
#     if not model_path.exists():
#         print(f"ERREUR: Modèle introuvable à {model_path}")
#         print("\nSolutions:")
#         print(f"1. Vérifiez que le fichier existe bien ici: {model_path}")
#         print("2. Si non, trouvez le bon chemin avec:")
#         print("   from pathlib import Path; print(list(Path('.').rglob('best.pt')))")
#         return

#     print(f"\nModèle trouvé à: {model_path}")

#     # Chargement et évaluation
#     model = YOLO(str(model_path))
#     metrics = model.val(
#         data=str(base_dir / "data" / "data.yaml"),  # Chemin absolu pour data.yaml
#         split="val",
#         device="0"
#     )

#     # Affichage détaillé
#     print("\n=== RÉSULTATS D'ÉVALUATION ===")
#     print(f"mAP50-95: {metrics.box.map:.4f}")
#     print(f"mAP50: {metrics.box.map50:.4f}")
#     print(f"mAP75: {metrics.box.map75:.4f}")
#     print("\nPerformance par classe:")
#     for i, name in enumerate(metrics.names):
#         print(f"- {name}: {metrics.box.maps[i]:.4f}")

# if __name__ == "__main__":
#     evaluate_model()

# from ultralytics import YOLO
# from pathlib import Path
# import os

# def evaluate_model():
#     # === 1. Trouver automatiquement le modèle ===
#     modeles_trouves = list(Path('.').rglob('best.pt'))
    
#     if not modeles_trouves:
#         print("Aucun modèle best.pt trouvé. Vérifiez que :")
#         print("1. L'entraînement a bien été complété")
#         print("2. Le modèle est dans un sous-dossier du projet")
#         return
    
#     # Prendre le premier modèle trouvé (modifiez l'index si nécessaire)
#     model_path = modeles_trouves[0].absolute()
#     print(f"\nModèle sélectionné : {model_path}")

#     # === 2. Vérifier le data.yaml ===
#     data_yaml = Path("data/data.yaml")
#     if not data_yaml.exists():
#         print("\nERREUR : data.yaml introuvable")
#         print(f"Cherché à : {data_yaml.absolute()}")
#         print("Solutions :")
#         print("1. Vérifiez que data.yaml est dans le dossier data/")
#         print("2. Spécifiez le bon chemin avec data=chemin/absolu/data.yaml")
#         return

#     # === 3. Évaluation ===
#     print("\nDébut de l'évaluation...")
#     try:
#         model = YOLO(str(model_path))
#         metrics = model.val(
#             data=str(data_yaml),
#             split="val",
#             device="0",  # "cpu" si pas de GPU
#             verbose=True
#         )
        
#         # === 4. Affichage des résultats ===
#         print("\n" + "="*50)
#         print("RÉSULTATS D'ÉVALUATION :")
#         print("="*50)
#         print(f"mAP50-95 (moyenne) : {metrics.box.map:.4f}")
#         print(f"mAP50 : {metrics.box.map50:.4f}")
#         print(f"Précision : {metrics.box.precision:.4f}")
#         print(f"Rappel : {metrics.box.recall:.4f}")
#         print("\nPerformance par classe :")
#         for i, name in enumerate(metrics.names):
#             print(f"- {name}: {metrics.box.maps[i]:.4f}")
#         print("="*50)
        
#     except Exception as e:
#         print(f"\nERREUR pendant l'évaluation : {str(e)}")
#         print("Causes possibles :")
#         print("1. Incompatibilité entre le modèle et data.yaml")
#         print("2. Problème de version d'Ultralytics")
#         print("3. Fichier de modèle corrompu")

# if __name__ == "__main__":
#     print("=== Début de l'évaluation ===")
#     evaluate_model()
#     print("=== Fin ===")

from ultralytics import YOLO
from pathlib import Path
import os

def evaluate_model():
    # === Chemins Absolus ===
    BASE_DIR = Path(__file__).parent.parent  # Racine du projet
    MODEL_PATH = BASE_DIR / "scripts" / "runs" / "segment" / "mon_modele_seg4" / "weights" / "best.pt"
    DATA_YAML = BASE_DIR / "data" / "data.yaml"

    # === Vérifications ===
    print("\n=== VÉRIFICATIONS ===")
    print(f"Dossier racine : {BASE_DIR}")
    print(f"Modèle : {MODEL_PATH} - Existe : {MODEL_PATH.exists()}")
    print(f"Data YAML : {DATA_YAML} - Existe : {DATA_YAML.exists()}")

    if not MODEL_PATH.exists():
        print("\nERREUR : Modèle introuvable")
        print("Solutions :")
        print(f"1. Vérifiez que {MODEL_PATH} existe")
        print("2. Cherchez avec : print(list(Path('.').rglob('best.pt')))")
        return

    if not DATA_YAML.exists():
        print("\nERREUR : data.yaml introuvable")
        print("Solutions :")
        print(f"1. Placez data.yaml dans {BASE_DIR/'data'}")
        print(f"2. Vérifiez le contenu de {BASE_DIR/'data'} : {os.listdir(BASE_DIR/'data')}")
        return

    # === Évaluation ===
    print("\n=== DÉBUT ÉVALUATION ===")
    try:
        model = YOLO(str(MODEL_PATH))
        metrics = model.val(
            data=str(DATA_YAML),
            split="val",
            device="0",
            verbose=True
        )

        # === Affichage Résultats ===
        print("\n=== RÉSULTATS ===")
        print(f"mAP50-95: {metrics.box.map:.4f}")
        print(f"mAP50: {metrics.box.map50:.4f}")
        print("\nPar classe:")
        for i, name in enumerate(metrics.names):
            print(f"{name}: {metrics.box.maps[i]:.4f}")

    except Exception as e:
        print(f"\nERREUR : {str(e)}")
        print("Causes possibles :")
        print("- Incompatibilité modèle/data.yaml")
        print("- Problème de version d'Ultralytics")

if __name__ == "__main__":
    evaluate_model()