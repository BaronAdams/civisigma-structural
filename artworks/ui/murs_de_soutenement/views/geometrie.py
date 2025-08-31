from PySide6.QtWidgets import (QDialog,QApplication)
from PySide6.QtGui import QAction
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.views.geomurpoids import GeoMurPoids
from artworks.ui.murs_de_soutenement.views.geomurL import GeoMurL
from artworks.ui.murs_de_soutenement.views.geomurT import GeoMurT
from artworks.ui.murs_de_soutenement.views.geomurT_contrefort import GeoMurTContrefort
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state

class GeometrieDialog(QDialog):
    def __init__(self, manager=None,state=mur_soutenement_default_state, is_new_project=True):
        super().__init__()
        self.state = state
        self.manager = manager
        self.is_new_project = is_new_project
        self.resultats = {}
        self.active_dialog = None
        self.show_geo_dialog(self.state.data["Géométrie"].get("type_mur","Mur en T"))
        
    def exec(self):
        return QDialog.DialogCode.Accepted if self.resultats else QDialog.DialogCode.Rejected

    def show_geo_dialog(self, type_mur):
        if type_mur == "Mur poids":
            self.active_dialog = GeoMurPoids(self.state, self.callback_reload, self.is_new_project, self.manager)
        elif type_mur == "Mur en T":
            self.active_dialog = GeoMurT(self.state, self.callback_reload, self.is_new_project, self.manager)
        elif type_mur == "Mur en T  avec contrefort":
            self.active_dialog = GeoMurTContrefort(self.state, self.callback_reload, self.is_new_project, self.manager)
        elif type_mur == "Mur en L":
            self.active_dialog = GeoMurL(self.state, self.callback_reload, self.is_new_project, self.manager)

        if self.active_dialog.exec():
            self.resultats = self.active_dialog.results()

    def callback_reload(self, new_type_mur=None):
        if new_type_mur and new_type_mur != self.state.data["Géométrie"].get("type_mur"):
            # self.state.update("Géometrie", {"type_mur": new_type_mur})
            self.show_geo_dialog(new_type_mur)
        else:
            print("Prise des données géométriques: OK")
    
    def results(self):
        return self.resultats

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = GeometrieDialog()
    dialog.show()
    sys.exit(app.exec())
