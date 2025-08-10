import os
from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

def afficher_2_images(image1_name, image2_name, dossier_input="input", extensions=('.jpg', '.png', '.jpeg', '.webp')):
    """
    Affiche 2 images spécifiques du dossier input avec disposition esthétique et dimensions égales
    
    Args:
        image1_name (str): Nom de la première image à afficher
        image2_name (str): Nom de la deuxième image à afficher
        dossier_input (str): Chemin vers le dossier contenant les images
        extensions (tuple): Extensions d'images à rechercher
    """
    # Vérification du dossier
    if not os.path.exists(dossier_input):
        print(f"Erreur: Dossier '{dossier_input}' introuvable!")
        return

    # Récupération du nom du dossier pour le titre
    nom_dossier = os.path.basename(os.path.normpath(dossier_input))
    
    # Vérification des images sélectionnées
    selected_images = []
    for img_name in [image1_name, image2_name]:
        if not img_name.lower().endswith(extensions):
            print(f"Erreur: L'image {img_name} n'a pas une extension valide ({extensions})")
            return
        if not os.path.exists(os.path.join(dossier_input, img_name)):
            print(f"Erreur: L'image {img_name} n'existe pas dans le dossier {dossier_input}")
            return
        selected_images.append(img_name)
    
    # Création de la figure
    plt.figure(figsize=(12, 6))
    plt.suptitle(f"Comparaison d'images: {nom_dossier}", fontsize=16, y=1.02)
    
    # Configuration de la grille
    gs = gridspec.GridSpec(1, 2, width_ratios=[1, 1], wspace=0.2, hspace=0)
    
    # Détermination de la taille commune
    images = []
    sizes = []
    for img_name in selected_images:
        img_path = os.path.join(dossier_input, img_name)
        img = Image.open(img_path)
        images.append(img)
        sizes.append(img.size)
    
    # Trouver la taille minimale (largeur, hauteur) pour les deux images
    min_width = min(s[0] for s in sizes)
    min_height = min(s[1] for s in sizes)
    
    # Affichage des images
    for i, (img_name, img) in enumerate(zip(selected_images, images)):
        ax = plt.subplot(gs[i])
        try:
            # Redimensionner l'image pour qu'elle ait la même taille que la plus petite
            img_resized = img.resize((min_width, min_height), Image.Resampling.LANCZOS)
            
            ax.imshow(img_resized)
            # ax.set_title(os.path.splitext(img_name)[0], fontsize=12, pad=10, fontweight='semibold')
            ax.axis('off')
            
            # Cadre décoratif
            for spine in ax.spines.values():
                spine.set_visible(True)
                spine.set_color('#dddddd')
                spine.set_linewidth(2)
                
        except Exception as e:
            ax.text(0.5, 0.5, f"Erreur\n{str(e)}", ha='center')
            ax.axis('off')

    plt.tight_layout()
    plt.show()

def lister_images(dossier_input="input", extensions=('.jpg', '.png', '.jpeg', '.webp')):
    """
    Liste les images disponibles dans le dossier d'entrée
    
    Args:
        dossier_input (str): Chemin vers le dossier contenant les images
        extensions (tuple): Extensions d'images à rechercher
    
    Returns:
        list: Liste des noms d'images trouvées
    """
    if not os.path.exists(dossier_input):
        print(f"Erreur: Dossier '{dossier_input}' introuvable!")
        return []
    
    images = [f for f in os.listdir(dossier_input) if f.lower().endswith(extensions)]
    
    if not images:
        print(f"Aucune image trouvée dans {dossier_input} avec les extensions {extensions}")
    
    return images

if __name__ == "__main__":
    # Configuration
    dossier_input = "../Plus/InternationalStyle"  # Chemin vers le dossier contenant les images
    
    # Lister les images disponibles
    images_disponibles = lister_images(dossier_input)
    
    if len(images_disponibles) < 2:
        print(f"Le dossier doit contenir au moins 2 images (trouvé {len(images_disponibles)})")
    else:
        print("Images disponibles:")
        for i, img in enumerate(images_disponibles, 1):
            print(f"{i}. {img}")
        
        # Demander à l'utilisateur de choisir 2 images
        try:
            choix1 = int(input("\nEntrez le numéro de la première image: ")) - 1
            choix2 = int(input("Entrez le numéro de la deuxième image: ")) - 1
            
            if choix1 < 0 or choix2 < 0 or choix1 >= len(images_disponibles) or choix2 >= len(images_disponibles):
                print("Erreur: Numéro d'image invalide!")
            elif choix1 == choix2:
                print("Erreur: Vous devez sélectionner deux images différentes!")
            else:
                # Afficher les images sélectionnées
                afficher_2_images(images_disponibles[choix1], images_disponibles[choix2], dossier_input)
        except ValueError:
            print("Erreur: Veuillez entrer des numéros valides!")