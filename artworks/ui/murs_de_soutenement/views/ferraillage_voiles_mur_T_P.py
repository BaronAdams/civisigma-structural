from PySide6.QtWidgets import (QDialog,QApplication)
from PySide6.QtGui import QAction
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.views.ferraillage_voiles_ap_mur_T_P import AciersPrincipauxVoileMur_T_P
from artworks.ui.murs_de_soutenement.views.ferraillage_voiles_as_mur_T_P import AciersSecondairesVoileMur_T_P
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state

class FerraillageVoileMur_T_P_Dialog(QDialog):
    def __init__(self, manager=None,state=mur_soutenement_default_state, is_new_project=True):
        super().__init__()
        self.state = state
        self.manager = manager
        self.is_new_project = is_new_project
        self.resultats = {}
        self.active_dialog = None
        self.show_geo_dialog("Aciers principaux")
        
    def exec(self):
        return QDialog.DialogCode.Accepted if self.resultats else QDialog.DialogCode.Rejected

    def show_geo_dialog(self, aciers):
        if aciers == "Aciers secondaires":
            active_dialog = AciersSecondairesVoileMur_T_P(self.state, self.callback_reload, self.is_new_project, self.manager)
        elif aciers == "Aciers principaux":
            active_dialog = AciersPrincipauxVoileMur_T_P(self.state, self.callback_reload, self.is_new_project, self.manager)
            
        if active_dialog.exec():
            self.resultats = active_dialog.results()

    def callback_reload(self, new_aciers=None):
        if new_aciers and new_aciers != self.state.data["Ferraillage"].get("Voile"):
            # self.state.update("Géometrie", {"type_mur": new_type_mur})
            self.show_geo_dialog(new_aciers)
        else:
            print("Prise des données géométriques: OK")
    
    def results(self):
        return self.resultats

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = FerraillageVoileMur_T_P_Dialog()
    dialog.show()
    sys.exit(app.exec())
