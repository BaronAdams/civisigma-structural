# from ui.dalots.ui_files.materiaux import Ui_Materiaux
from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path

current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.generated.chaussee import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.utils.validators import float_validator
from artworks.state.main import dalot_default_state

class FerraillageDialog(QDialog):
    def __init__(self, manager=None,state=dalot_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setFixedSize(881, 443)
        self.ui.boutonTerminer.setDefault(True)
        
        self.state = state
        self.manager = manager
        self.is_new_project = is_new_project
        
        self.set_dialog_title_and_icon()
        # self.init_from_state()
        # self.enable_disable_end_button()
        # self.init_validators()
        # self.connect_slots()
        
        # self.enableDisableSuperStructuresGroup(self.ui.inputLargeurChaussee.text())
        # self.setEpaisseursChaussee(self.ui.inputHauteurRemblai.text())
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/icons-2x/road.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Ferraiilage partiel")
    
    def init_from_state(self):
        if self.state.data["Chaussée"].get("hauteur_remblai"):
            self.ui.inputHauteurRemblai.setText(str(self.state.data["Chaussée"].get("hauteur_remblai")))
        elif self.state.data["Chaussée"].get("hauteur_remblai") == 0.0:
            self.ui.inputHauteurRemblai.setText("0.0")
            
        if self.state.data["Chaussée"].get("largeur_trottoir_gauche"):
            self.ui.inputLargeurTrottoirGauche.setText(str(self.state.data["Chaussée"].get("largeur_trottoir_gauche")))
        elif self.state.data["Chaussée"].get("largeur_trottoir_gauche") == 0.0:
            self.ui.inputLargeurTrottoirGauche.setText("0.0")
            
        if self.state.data["Chaussée"].get("largeur_terre_plein_gauche"):
            self.ui.inputLargeurTerrePleinGauche.setText(str(self.state.data["Chaussée"].get("largeur_terre_plein_gauche")))
        elif self.state.data["Chaussée"].get("largeur_terre_plein_gauche") == 0.0:
            self.ui.inputLargeurTerrePleinGauche.setText("0.0")
            
        if self.state.data["Chaussée"].get("largeur_trottoir_droit"):
            self.ui.inputLargeurTrottoirDroit.setText(str(self.state.data["Chaussée"].get("largeur_trottoir_droit")))
        elif self.state.data["Chaussée"].get("largeur_trottoir_droit") == 0.0:
            self.ui.inputLargeurTrottoirDroit.setText("0.0")
            
        if self.state.data["Chaussée"].get("largeur_terre_plein_droit"):
            self.ui.inputLargeurTerrePleinDroit.setText(str(self.state.data["Chaussée"].get("largeur_terre_plein_droit")))
        elif self.state.data["Chaussée"].get("largeur_terre_plein_droit") == 0.0:
            self.ui.inputLargeurTerrePleinDroit.setText("0.0")
        
        if self.state.data["Chaussée"].get("largeur_chaussee"):
            self.ui.inputLargeurChaussee.setText(str(self.state.data["Chaussée"].get("largeur_chaussee")))
            
        if self.state.data["Chaussée"].get("epaisseur_enrobe"):
            self.ui.inputEpEnrobe.setText(str(self.state.data["Chaussée"].get("epaisseur_enrobe")))
        
        if self.state.data["Chaussée"].get("epaisseur_etancheite"):
            self.ui.inputEpEtancheite.setText(str(self.state.data["Chaussée"].get("epaisseur_etancheite")))
            
        if self.state.data["Chaussée"].get("dispositifs_retenue_trottoir_gauche"):
            self.ui.comboBoxDispositifsTrottGauche.setCurrentText(self.state.data["Chaussée"].get("dispositifs_retenue_trottoir_gauche"))
            
        if self.state.data["Chaussée"].get("bordure_de_trottoir_gauche"):
            self.ui.comboBoxBordureTrottGauche.setCurrentText(self.state.data["Chaussée"].get("bordure_de_trottoir_gauche"))
        
        if self.state.data["Chaussée"].get("dispositifs_retenue_trottoir_droit"):
            self.ui.comboBoxDispositifsTrottDroit.setCurrentText(self.state.data["Chaussée"].get("dispositifs_retenue_trottoir_droit"))
        
        if self.state.data["Chaussée"].get("bordure_de_trottoir_droit"):
            self.ui.comboBoxBordureTrottDroit.setCurrentText(self.state.data["Chaussée"].get("bordure_de_trottoir_droit"))

    def init_validators(self):
        self.ui.inputEpEnrobe.setValidator(float_validator)
        self.ui.inputEpEtancheite.setValidator(float_validator)
        self.ui.inputHauteurRemblai.setValidator(float_validator)
        self.ui.inputLargeurChaussee.setValidator(float_validator)
        self.ui.inputLargeurTrottoirDroit.setValidator(float_validator)
        self.ui.inputLargeurTerrePleinDroit.setValidator(float_validator)
        self.ui.inputLargeurTrottoirGauche.setValidator(float_validator)
        self.ui.inputLargeurTerrePleinGauche.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
        self.ui.inputLargeurChaussee.textChanged.connect(self.enableDisableSuperStructuresGroup)
        self.ui.inputHauteurRemblai.textChanged.connect(self.setEpaisseursChaussee)
        self.ui.inputLargeurTrottoirDroit.textChanged.connect(self.enableDisableBorduresDroitCombobox)
        self.ui.inputLargeurTrottoirGauche.textChanged.connect(self.enableDisableBorduresGaucheCombobox)
            
    def setEpaisseursChaussee(self,text):
        if not text or float(text) == 0 :
            self.ui.inputEpEnrobe.setText("0.08")
            self.ui.inputEpEtancheite.setText("0.03")
        else:
            self.ui.inputEpEnrobe.setText("0.20")
            self.ui.inputEpEtancheite.setText("0.00")
    
    def enableDisableSuperStructuresGroup(self,text):
        if not text or float(text) == 0 :
            self.ui.groupBoxSuperStructures.setEnabled(False)
        else:
            self.ui.groupBoxSuperStructures.setEnabled(True)
            
    def enableDisableBorduresDroitCombobox(self,text):
        self.ui.inputLargeurTrottoirGauche.setText(text)
        if not text or float(text) == 0 :
            self.ui.comboBoxBordureTrottDroit.setEnabled(False)
        else:
            self.ui.comboBoxBordureTrottDroit.setEnabled(True)
            
    def enableDisableBorduresGaucheCombobox(self,text):
        self.ui.inputLargeurTrottoirDroit.setText(text)
        if not text or float(text) == 0 :
            self.ui.comboBoxBordureTrottGauche.setEnabled(False)
        else:
            self.ui.comboBoxBordureTrottGauche.setEnabled(True)
    
    def results(self):
        return {
            "hauteur_remblai": float(self.ui.inputHauteurRemblai.text()) if self.ui.inputHauteurRemblai.text() else None,
            "largeur_trottoir_gauche": float(self.ui.inputLargeurTrottoirGauche.text()) if self.ui.inputLargeurTrottoirGauche.text() else None,
            "largeur_terre_plein_gauche": float(self.ui.inputLargeurTerrePleinGauche.text()) if self.ui.inputLargeurTerrePleinGauche.text() else None,
            "largeur_trottoir_droit": float(self.ui.inputLargeurTrottoirDroit.text()) if self.ui.inputLargeurTrottoirDroit.text() else None,
            "largeur_terre_plein_droit": float(self.ui.inputLargeurTerrePleinDroit.text()) if self.ui.inputLargeurTerrePleinDroit.text() else None,
            "largeur_chaussee": float(self.ui.inputLargeurChaussee.text()) if self.ui.inputLargeurChaussee.text() else None,
            "epaisseur_enrobe": float(self.ui.inputEpEnrobe.text()) if self.ui.inputEpEnrobe.text() else None,
            "epaisseur_etancheite": float(self.ui.inputEpEtancheite.text()) if self.ui.inputEpEtancheite.text() else None,
            "dispositifs_retenue_trottoir_gauche": self.ui.comboBoxDispositifsTrottGauche.currentText(),
            "bordure_de_trottoir_gauche": self.ui.comboBoxBordureTrottGauche.currentText(),
            "dispositifs_retenue_trottoir_droit": self.ui.comboBoxDispositifsTrottDroit.currentText(),
            "bordure_de_trottoir_droit": self.ui.comboBoxBordureTrottDroit.currentText(),
        }
        
    def validate(self):
        if not self.ui.inputHauteurRemblai.text() or not self.ui.inputLargeurChaussee.text() or not self.ui.inputLargeurTrottoirGauche.text() or not self.ui.inputLargeurTrottoirDroit.text() or not self.ui.inputLargeurTerrePleinDroit.text() or not self.ui.inputLargeurTerrePleinGauche.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires (*)")
            return
        
        if float(self.ui.inputLargeurChaussee.text()) == 0:
            QMessageBox.warning(self, "Erreur d'assignation", "La largeur de la chaussée ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
            return
        
        if not self.ui.inputEpEnrobe.text() or not self.ui.inputEpEtancheite.text():
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir les épaisseurs d'enrobés de la chaussée")
            return
        
        self.state.update("Chaussée",self.results())
        self.accept()
        self.manager.next()
        
    def end_validate(self):
        if not self.ui.inputHauteurRemblai.text() or not self.ui.inputLargeurChaussee.text() or not self.ui.inputLargeurTrottoirGauche.text() or not self.ui.inputLargeurTrottoirDroit.text() or not self.ui.inputLargeurTerrePleinDroit.text() or not self.ui.inputLargeurTerrePleinGauche.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires (*)")
            return
        
        if float(self.ui.inputLargeurChaussee.text()) == 0:
            QMessageBox.warning(self, "Erreur d'assignation", "La largeur de la chaussée ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
            return
        
        if not self.ui.inputEpEnrobe.text() or not self.ui.inputEpEtancheite.text():
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir les épaisseurs d'enrobés de la chaussée")
            return
        
        self.state.update("Chaussée",self.results())
        self.accept()
    
    def go_previous(self):
        self.state.update("Chaussée",self.results())
        self.accept()
        self.manager.previous()
        
    def closeEvent(self,event):
        if not self.ui.inputEpEnrobe.text() or not self.ui.inputEpEtancheite.text() or not self.ui.inputHauteurRemblai.text() or not self.ui.inputLargeurChaussee.text() or not self.ui.inputLargeurTrottoirGauche.text() or not self.ui.inputLargeurTrottoirDroit.text() or not self.ui.inputLargeurTerrePleinDroit.text() or not self.ui.inputLargeurTerrePleinGauche.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires (*)")
            event.ignore()
            return
        
        if float(self.ui.inputLargeurChaussee.text()) == 0:
            QMessageBox.warning(self, "Erreur d'assignation", "La largeur de la chaussée ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
            event.ignore()
            return
        
        self.state.update("Chaussée",self.results())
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
    dialog = FerraillageDialog()
    dialog.show()
    sys.exit(app.exec())
