# from ui.dalots.ui_files.materiaux import Ui_Materiaux
from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.verifications_externes import Ui_Dialog
from artworks.ui.murs_de_soutenement.views.combinaisons_capacite_portante import CombinaisonsCapacitePortanteDialog
from artworks.ui.murs_de_soutenement.views.combinaisons_limite_excentrement import CombinaisonsLimiteExcentrementDialog
from artworks.ui.murs_de_soutenement.views.combinaisons_non_glissement import CombinaisonsNonGlissementDialog
from artworks.ui.murs_de_soutenement.views.combinaisons_tassement import CombinaisonsTassementDialog
from artworks.ui.murs_de_soutenement.views.combinaisons_renversement import CombinaisonsRenversementDialog
from artworks.ui.murs_de_soutenement.views.resultats_sismiques import ResultatsSismiquesDialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state
from artworks.utils.validators import float_validator
from artworks.data.constants import *

class VerificationsExternesDialog(QDialog):
    def __init__(self, state=mur_soutenement_default_state, callback_reload=None):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.boutonCombinaisonsSismiques.setText("Voir les résultats")
            
        self.state = state
        self.callback = callback_reload
                   
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons/document-task.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Vérifications externes")
    
    def init_from_state(self):
        if self.state.data["Vérifications"]["Externes"].get("non_glissement_elu"):
            self.ui.inputVerificationNonGlissementELU.setText("Vérifiée")
            self.ui.inputVerificationNonGlissementELU.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerificationNonGlissementELU.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Externes"].get("limite_excentrement_els"):
            self.ui.inputLimiteExcentrementELS.setText("Vérifiée")
            self.ui.inputLimiteExcentrementELS.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputLimiteExcentrementELS.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if self.state.data["Vérifications"]["Externes"].get("limite_excentrement_elu"):
            self.ui.inputLimiteExcentrementELU.setText("Vérifiée")
            self.ui.inputLimiteExcentrementELU.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputLimiteExcentrementELU.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Externes"].get("renversement_elu"):
            self.ui.inputVerificationRenversementELU.setText("Vérifiée")
            self.ui.inputVerificationRenversementELU.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerificationRenversementELU.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Externes"].get("renversement_els"):
            self.ui.inputVerificationRenversementELS.setText("Vérifiée")
            self.ui.inputVerificationRenversementELS.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerificationRenversementELS.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Externes"].get("tassement_els"):
            self.ui.inputVerificationTassementELS.setText("Vérifiée")
            self.ui.inputVerificationTassementELS.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerificationTassementELS.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Externes"].get("capacite_portante_elu"):
            self.ui.inputVerificationCapacitePortanteELU.setText("Vérifiée")
            self.ui.inputVerificationCapacitePortanteELU.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerificationCapacitePortanteELU.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Externes"].get("capacite_portante_els"):
            self.ui.inputVerificationCapacitePortanteELS.setText("Vérifiée")
            self.ui.inputVerificationCapacitePortanteELS.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerificationCapacitePortanteELS.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Externes"].get("capacite_portante_sismique"):
            self.ui.inputVerificationCapacitePortanteSismique.setText("Vérifiée")
            self.ui.inputVerificationCapacitePortanteSismique.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerificationCapacitePortanteSismique.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Externes"].get("glissement_sismique"):
            self.ui.inputVerificationGlissementSismique.setText("Vérifiée")
            self.ui.inputVerificationGlissementSismique.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerificationGlissementSismique.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Paramètres sismiques"].get("pas_de_dimensionnement_sismique"):
            self.ui.groupBoxVerificationsSismiques.setEnabled(False)
            self.ui.inputVerificationCapacitePortanteSismique.setStyleSheet("background-color: #d0d0d0;")
            self.ui.inputVerificationGlissementSismique.setStyleSheet("background-color: #d0d0d0;")
        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)
        self.ui.boutonCombinaisonsCapacitePortante.clicked.connect(self.open_combinaisons_capcite_portante)
        self.ui.boutonCombinaisonsExcentrement.clicked.connect(self.open_combinaisons_limite_excentrement)
        self.ui.boutonCombinaisonsTassement.clicked.connect(self.open_combinaisons_tassement)
        self.ui.boutonCombinaisonsNonGlissement.clicked.connect(self.open_combinaisons_non_glissement)
        self.ui.boutonCombinaisonsRenversement.clicked.connect(self.open_combinaisons_renversement)
        self.ui.boutonCombinaisonsSismiques.clicked.connect(self.open_resultats_sismiques)
        self.ui.radioButtonStabiliteExterne.toggled.connect(self.on_radio_selected)
        self.ui.radioButtonStabiliteInterne.toggled.connect(self.on_radio_selected)
        
    def open_combinaisons_capcite_portante(self):
        dialog = CombinaisonsCapacitePortanteDialog(state=self.state)
        dialog.exec()
    
    def open_combinaisons_non_glissement(self):
        dialog = CombinaisonsNonGlissementDialog(state=self.state)
        dialog.exec()
        
    def open_combinaisons_tassement(self):
        dialog = CombinaisonsTassementDialog(state=self.state)
        dialog.exec()
        
    def open_combinaisons_limite_excentrement(self):
        dialog = CombinaisonsLimiteExcentrementDialog(state=self.state)
        dialog.exec()
        
    def open_combinaisons_renversement(self):
        dialog = CombinaisonsRenversementDialog(state=self.state)
        dialog.exec()
        
    def open_resultats_sismiques(self):
        dialog = ResultatsSismiquesDialog(state=self.state)
        dialog.exec()
    
    def on_radio_selected(self):
        radio = self.sender()
        if radio.isChecked():
            self.accept()
            self.callback(radio.text())
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = VerificationsExternesDialog()
    dialog.show()
    sys.exit(app.exec())
