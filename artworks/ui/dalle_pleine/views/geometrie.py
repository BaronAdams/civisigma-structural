from PySide6.QtWidgets import (QDialog,QApplication)
from PySide6.QtGui import QAction
import sys
from pathlib import Path

current_dir = Path(__file__).parent
sys.path.append(str(current_dir))
from artworks.ui.dalle_pleine.views.geo_panneau_continu import GeoPanneauContinuDialog
from artworks.ui.dalle_pleine.views.geo_panneau_isole import GeoPanneauIsoleDialog
sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import dalle_pleine_default_state

class GeometrieDialog(QDialog):
    def __init__(self, manager=None,state=dalle_pleine_default_state, is_new_project=True):
        super().__init__()
        self.state = state
        self.manager = manager
        self.is_new_project = is_new_project
        self.resultats = {}
        self.active_dialog = None
        self.show_geo_dialog(self.state.data["Géométrie"].get("type_panneau","Isolé"))
        
    def exec(self):
        return QDialog.DialogCode.Accepted if self.resultats else QDialog.DialogCode.Rejected

    def show_geo_dialog(self, type_panneau):
        if type_panneau == "Isolé":
            self.active_dialog = GeoPanneauIsoleDialog(self.state, self.callback_reload, self.is_new_project, self.manager)
        elif type_panneau == "Continu":
            self.active_dialog = GeoPanneauContinuDialog(self.state, self.callback_reload, self.is_new_project, self.manager)
    
        if self.active_dialog.exec():
            self.resultats = self.active_dialog.results()

    def callback_reload(self, new_type_panneau=None):
        if new_type_panneau and new_type_panneau != self.state.data["Géométrie"].get("type_panneau"):
            # self.state.update("Géometrie", {"type_panneau": new_type_panneau})
            self.show_geo_dialog(new_type_panneau)
        else:
            print("Prise des données géométriques: OK")
    
    def results(self):
        return self.resultats

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = GeometrieDialog()
    dialog.show()
    sys.exit(app.exec())
