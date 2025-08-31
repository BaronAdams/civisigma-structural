from PySide6.QtCore import QSize
from PySide6.QtGui import  QIcon
from PySide6.QtWidgets import QApplication, QDialog,  QMessageBox
import sys
from pathlib import Path

# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.generated.voie_portee import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.utils.validators import float_validator
from artworks.state.main import dalot_default_state

class VoiePorteeDialog(QDialog):
    def __init__(self, manager=None,state=dalot_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setFixedSize(348, 484)
        self.ui.boutonSuivant.setDefault(True)
        
        self.state = state
        self.manager = manager
        self.is_new_project = is_new_project
        
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.enable_disable_end_button()
        self.init_validators()
        self.connect_slots()
    # setupUi
    
    def set_dialog_title_and_icon(self):
        self.setWindowTitle("Voie portée")
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/icon-biais.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
    
    def init_from_state(self):
        if self.state.data["Voie portée"].get("biais_geometrique"):
            self.ui.inputBiaisGeometrique.setText(str(self.state.data["Voie portée"].get("biais_geometrique")))
        if self.state.data["Voie portée"].get("biais_franchissement"):
            self.ui.inputBiaisFranchissement.setText(str(self.state.data["Voie portée"].get("biais_franchissement")))
    
    def init_validators(self):
        self.ui.inputBiaisGeometrique.setValidator(float_validator)
        self.ui.inputBiaisFranchissement.setValidator(float_validator)
    
    def connect_slots(self):
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
            
    def results(self):
        return {
            "biais_geometrique": float(self.ui.inputBiaisGeometrique.text()) if self.ui.inputBiaisGeometrique.text() else None,
            "biais_franchissement": float(self.ui.inputBiaisFranchissement.text()) if self.ui.inputBiaisFranchissement.text() else None
        }
        
    def validate(self):
        if not self.ui.inputBiaisFranchissement.text() or not self.ui.inputBiaisGeometrique.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            return
        
        if float(self.ui.inputBiaisGeometrique.text().strip()) > 100 or float(self.ui.inputBiaisGeometrique.text().strip()) < 70 :
            QMessageBox.warning(self, "Erreur d'assignation de valeur", "Le biais géométrique doit être modéré entre 70 et 100 grad(ouvrage droit). Veuillez corriger sa valeur")
            # self.ui.inputBiaisGeometrique.setText("100")
            return
        
        if float(self.ui.inputBiaisFranchissement.text().strip()) > 100 or float(self.ui.inputBiaisFranchissement.text().strip()) < 70 :
            QMessageBox.warning(self, "Erreur d'assignation de valeur", "Le biais de franchissement doit être modéré entre 70 et 100 grad(ouvrage droit). Veuillez corriger sa valeur")
            # self.ui.inputBiaisGeometrique.setText("100")
            return
        
        self.state.update("Voie portée",self.results())
        self.accept()
        self.manager.next()
    
    def end_validate(self):
        if not self.ui.inputBiaisFranchissement.text() or not self.ui.inputBiaisGeometrique.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            return
        
        if float(self.ui.inputBiaisGeometrique.text().strip()) > 100 or float(self.ui.inputBiaisGeometrique.text().strip()) < 70 :
            QMessageBox.warning(self, "Erreur d'assignation de valeur", "Le biais géométrique doit être modéré entre 70 et 100 grad(ouvrage droit). Veuillez corriger sa valeur")
            # self.ui.inputBiaisGeometrique.setText("100")
            return
        
        if float(self.ui.inputBiaisFranchissement.text().strip()) > 100 or float(self.ui.inputBiaisFranchissement.text().strip()) < 70 :
            QMessageBox.warning(self, "Erreur d'assignation de valeur", "Le biais de franchissement doit être modéré entre 70 et 100 grad(ouvrage droit). Veuillez corriger sa valeur")
            # self.ui.inputBiaisGeometrique.setText("100")
            return
        
        self.state.update("Voie portée",self.results())
        self.accept()
    
    def go_previous(self):
        self.state.update("Voie portée",self.results())
        self.accept()
        self.manager.previous()
        
    def closeEvent(self,event):
        if not self.ui.inputBiaisFranchissement.text() or not self.ui.inputBiaisGeometrique.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            event.ignore()
            return
        
        if float(self.ui.inputBiaisGeometrique.text().strip()) > 100 or float(self.ui.inputBiaisGeometrique.text().strip()) < 70 :
            QMessageBox.warning(self, "Erreur d'assignation de valeur", "Le biais géométrique est entre 100 et 200 grad. Veuillez corriger sa valeur")
            event.ignore()
            return
        
        if float(self.ui.inputBiaisFranchissement.text().strip()) > 100 or float(self.ui.inputBiaisFranchissement.text().strip()) < 70 :
            QMessageBox.warning(self, "Erreur d'assignation de valeur", "Le biais de franchissement doit être modéré entre 70 et 100 grad(ouvrage droit). Veuillez corriger sa valeur")
            event.ignore()
            return
        
        self.state.update("Voie portée",self.results())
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
    dialog = VoiePorteeDialog()
    dialog.show()
    sys.exit(app.exec())
