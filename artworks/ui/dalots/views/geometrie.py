from PySide6.QtWidgets import (QDialog,QApplication)
from PySide6.QtGui import QAction
import sys
from pathlib import Path

# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.views.geo1comp import Geo1Dialog
from artworks.ui.dalots.views.geo2comp import Geo2Dialog
from artworks.ui.dalots.views.geo3comp import Geo3Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import dalot_default_state

class GeometrieDialog(QDialog):
    def __init__(self, manager=None,state=dalot_default_state, is_new_project=True):
        super().__init__()
        self.state = state
        self.manager = manager
        self.is_new_project = is_new_project
        self.resultats = {}
        self.active_dialog = None
        self.show_geo_dialog(self.state.data["Géométrie"].get("nombre_ouvertures",1))
        
    def exec(self):
        return QDialog.DialogCode.Accepted if self.resultats else QDialog.DialogCode.Rejected

    def show_geo_dialog(self, nb_ouvertures):
        if nb_ouvertures == 1:
            self.active_dialog = Geo1Dialog(self.state, self.callback_reload, self.is_new_project, self.manager)
        elif nb_ouvertures == 2:
            self.active_dialog = Geo2Dialog(self.state, self.callback_reload, self.is_new_project, self.manager)
        elif nb_ouvertures == 3:
            self.active_dialog = Geo3Dialog(self.state, self.callback_reload, self.is_new_project, self.manager)

        if self.active_dialog.exec():
            self.resultats = self.active_dialog.results()

    def callback_reload(self, new_nb_ouvertures=None):
        if new_nb_ouvertures and new_nb_ouvertures != self.state.data["Géométrie"].get("nombre_ouvertures"):
            # self.state.update("Géometrie", {"nb_ouvertures": new_nb_ouvertures})
            self.show_geo_dialog(new_nb_ouvertures)
        else:
            print("Prise des données géométriques: OK")
    
    def results(self):
        return self.resultats

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = GeometrieDialog()
    dialog.show()
    sys.exit(app.exec())
