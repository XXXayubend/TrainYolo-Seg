import os

def verify_paths():
    base = r"C:\Users\khadh\Desktop\TrainYoloSegmentation\data"
    required = {
        'data.yaml': os.path.join(base, 'data.yaml'),
        'train images': os.path.join(base, 'train', 'images'),
        'valid images': os.path.join(base, 'valid', 'images')
    }
    
    for name, path in required.items():
        exists = os.path.exists(path)
        print(f"{name.ljust(15)}: {'✅' if exists else '❌'} {path}")
        if not exists:
            raise FileNotFoundError(f"Chemin introuvable: {path}")

verify_paths()