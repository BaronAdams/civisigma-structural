from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path

current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent))
from artworks.ui.dalle_pleine.generated.chargement import Ui_Dialog
sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import dalle_pleine_default_state
from artworks.utils.validators import float_validator
from artworks.data.constants import *

class ChargementDialog(QDialog):
    def __init__(self, manager=None,state=dalle_pleine_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.boutonSuivant.setDefault(True)
            
        self.state = state
        self.is_new_project = is_new_project
        self.manager = manager
            
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.enable_disable_end_button()
        # self.hide_show_palier_widgets()
        self.init_validators()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/icon-chargement.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Chargement")
    
    
    def init_from_state(self):
        if self.state.data["Chargement"].get("categorie_batiment"):
            self.ui.comboBoxCategorieBatiment.setCurrentText(self.state.data["Chargement"].get("categorie_batiment"))
            
        if self.state.data["Chargement"].get("charge_permanente_g"):
            self.ui.input_g.setText(str(self.state.data["Chargement"].get("charge_permanente_g")))
            
        if self.state.data["Chargement"].get("charge_exploitation_qk"):
            self.ui.input_qk.setText(str(self.state.data["Chargement"].get("charge_exploitation_qk")))
        
        if self.state.data["Chargement"].get("charge_permanente_G"):
            self.ui.inputG.setText(str(self.state.data["Chargement"].get("charge_permanente_G")))
        elif self.state.data["Géométrie"].get("epaisseur_dalle",0.2):
            self.ui.inputG.setText(str(25*self.state.data["Géométrie"].get("epaisseur_dalle",0.2)))
            

    def init_validators(self):
        self.ui.input_g.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.comboBoxCategorieBatiment.currentTextChanged.connect(self.update_qk)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
        self.ui.input_g.textChanged.connect(self.update_G)
    
    def update_qk(self,text):
        qk_dico = {
            "A":1.5,
            "B":2.5,
            "C1":2.5,
            "C2":4.0,
            "C3":4.0,
            "C4":5.0,
            "C5":5.0,
            "D1":5.0,
            "D2":5.0
        }
        self.ui.input_qk.setText(str(qk_dico[text]))
    
    def update_G(self,text):
        if text :
            self.ui.inputG.setText(str(float(text)+(25*self.state.data["Géométrie"].get("epaisseur_dalle",0.2))))
        else:
            self.ui.inputG.setText(str(round(25*self.state.data["Géométrie"].get("epaisseur_dalle",0.2),2)))
            
    def results(self):
        return {
            "categorie_batiment": self.ui.comboBoxCategorieBatiment.currentText(),
            "charge_permanente_g": float(self.ui.input_g.text()) if self.ui.input_g.text() else 0.0,
            "charge_permanente_G": float(self.ui.inputG.text()),
            "charge_exploitation_qk": float(self.ui.input_qk.text())
        }
        
    def validate(self):
        self.state.update("Chargement",self.results())
        self.accept()
        self.manager.next()
        
    def end_validate(self):
        self.state.update("Chargement",self.results())
        self.accept()
        
    def closeEvent(self,event):
        self.state.update("Chargement",self.results())
        if self.is_new_project:
            self.accept()
            self.manager.next()
        else:
            event.accept()
    
    def go_previous(self):
        self.state.update("Chargement",self.results())
        self.accept()
        self.manager.previous()
    
    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.boutonTerminer.setEnabled(False)
        else:
            self.ui.boutonTerminer.setEnabled(True)
            self.ui.boutonTerminer.setDefault(True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = ChargementDialog()
    dialog.show()
    sys.exit(app.exec())
