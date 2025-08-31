from PySide6.QtWidgets import QDialog, QApplication
from PySide6.QtCore import Qt
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.normes import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state

class NormesDialog(QDialog):
    def __init__(self, manager=None, state = mur_soutenement_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.boutonSuivant.setDefault(True)
            
        self.state = state
        self.is_new_project = is_new_project
        self.manager = manager
            
        self.init_from_state()
        self.enable_disable_end_button()
        self.connect_slots()
        
    def init_from_state(self):
        if self.state.data["Normes"].get("norme_geotechnique"):
            self.ui.comboBoxNormeGeotechnique.setCurrentText(self.state.data["Normes"].get("norme_geotechnique"))
            
        if self.state.data["Normes"].get("norme_sismique"):
            self.ui.comboBoxNormeSismique.setCurrentText(self.state.data["Normes"].get("norme_sismique"))
                
        if self.state.data["Normes"].get("norme_beton_arme"):
            self.ui.comboBoxNormeBetonArme.setCurrentText(self.state.data["Normes"].get("norme_beton_arme"))
                
        
    def connect_slots(self):
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
    
    def results(self):
        return {
            "norme_geotechnique": self.ui.comboBoxNormeGeotechnique.currentText(),
            "norme_sismique": self.ui.comboBoxNormeSismique.currentText(),
            "norme_beton_arme": self.ui.comboBoxNormeBetonArme.currentText()
        }
        
    def validate(self):
        self.state.update("Normes",self.results())
        self.accept()
        self.manager.next()
        
    def end_validate(self):
        self.state.update("Normes",self.results())
        self.accept()
        
        
    def closeEvent(self,event):
        self.state.update("Normes",self.results())
        if self.is_new_project:
            self.accept()
            self.manager.next()
        else:
            event.accept()
    
    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.boutonTerminer.setEnabled(False)
        else:
            self.ui.boutonTerminer.setEnabled(True)
            self.ui.boutonTerminer.setDefault(True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = NormesDialog()
    win.show()
    sys.exit(app.exec())        
