from PySide6.QtCore import Signal, QRunnable, QObject
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.modules.ouvrages.dalots.comp1.bilans import bilans_1comp
from artworks.modules.ouvrages.dalots.comp2.bilans import bilans_2comp
from artworks.modules.ouvrages.dalots.comp3.bilans import bilans_3comp

class CanvasUpdateSignals(QObject):
    progress = Signal(int)
    finished = Signal(dict)
    error = Signal(str)

class CanvasUpdateWorker(QRunnable):
    def __init__(self, state):
        super().__init__()
        self.signals = CanvasUpdateSignals()
        self.state = state

    def run(self):
        try:
            nb_ouvertures = self.state.data["Géométrie"].get("nombre_ouvertures")
            et, er, ep = self.state.data["Géométrie"].get("epaisseur_tablier"),self.state.data["Géométrie"].get("epaisseur_radier"),self.state.data["Géométrie"].get("epaisseur_piedroit")
            donnees_sol_remblai = {
                'phi': self.state.data["Terrains"].get("angle_frottement_remblai"),
                'gamma': self.state.data["Terrains"].get("poids_volumique_remblai"),
                'type_sol': self.state.data["Terrains"].get("type_sol_remblai"),
                'hauteur': self.state.data["Chaussée"].get("hauteur_remblai")
            }
            l, h = self.state.data["Géométrie"].get("largeur_ouverture") , self.state.data["Géométrie"].get("hauteur_ouverture") 
            lr = self.state.data["Chaussée"].get("largeur_chaussee")
            bilans = {}
            if nb_ouvertures == 1:
                bilans = bilans_1comp(et,er,ep,l,h,lr,donnees_sol_remblai)
            elif nb_ouvertures == 2 :
                bilans = bilans_2comp(et,er,ep,l,h,lr,donnees_sol_remblai)
            self.state.update("Bilans",bilans)
            self.signals.finished.emit(True)
        except Exception as e:
            self.signals.error.emit(str(e))