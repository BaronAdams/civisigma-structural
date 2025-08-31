import os
import sys

def resource_path(relative_path):
    """
    Renvoie le chemin absolu vers une ressource, compatible avec :
    - Développement local
    - Build Nuitka (onefile/onedir)
    """
    if getattr(sys, 'frozen', False):
        # Mode compilé - chemin de base = dossier de l'exécutable
        base_path = os.path.dirname(sys.argv[0])
    else:
        # Mode développement - chemin de base = racine du projet
        base_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    
    return os.path.join(base_path, relative_path)
