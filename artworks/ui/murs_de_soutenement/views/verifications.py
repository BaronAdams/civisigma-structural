from PySide6.QtWidgets import (QDialog,QApplication)
from PySide6.QtGui import QAction
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.views.verifications_externes import VerificationsExternesDialog
from artworks.ui.murs_de_soutenement.views.verifications_internes import VerificationsInternesDialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state

class VerificationsDialog(QDialog):
    def __init__(self,state=mur_soutenement_default_state):
        super().__init__()
        self.state = state
        self.resultats = {}
        self.active_dialog = None
        self.last_name = "Stabilité externe"
        self.show_verif_dialog("Stabilité externe")
        
        
    def exec(self):
        return QDialog.DialogCode.Accepted if self.resultats else QDialog.DialogCode.Rejected

    def show_verif_dialog(self, name):
        # print(name)
        if name == "Stabilité externe":
            self.active_dialog = VerificationsExternesDialog(self.state, self.callback_reload)
            self.last_name = "Stabilité externe"
        elif name == "Stabilité interne":
            self.active_dialog = VerificationsInternesDialog(self.state, self.callback_reload)
            self.last_name = "Stabilité interne"
        self.active_dialog.exec()

    def callback_reload(self, new_name=None):
        if new_name and new_name != self.last_name:
            # self.state.update("Géometrie", {"name": new_name})
            self.show_verif_dialog(new_name)
        else:
            print("Nothing")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = VerificationsDialog()
    dialog.show()
    sys.exit(app.exec())

