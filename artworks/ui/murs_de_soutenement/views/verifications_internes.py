# from ui.dalots.ui_files.materiaux import Ui_Materiaux
from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.verifications_internes import Ui_Dialog
from artworks.ui.murs_de_soutenement.views.limites_contraintes_els_mur_L import LimitesContraintesELS_Mur_L_Dialog
from artworks.ui.murs_de_soutenement.views.limites_contraintes_els_mur_t_contrefort import LimitesContraintesELS_Mur_T_Contrefort_Dialog
from artworks.ui.murs_de_soutenement.views.limites_contraintes_els_mur_t_p import LimitesContraintesELS_Mur_T_P_Dialog
from artworks.ui.murs_de_soutenement.views.verification_fleche import ResultatsFlecheDialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state
from artworks.utils.validators import float_validator
from artworks.data.constants import *


class VerificationsInternesDialog(QDialog):
    def __init__(self, state=mur_soutenement_default_state, callback_reload=None):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
            
        self.state = state
        self.callback = callback_reload
            
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons/document-task.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Vérifications internes")
    
    def init_from_state(self):
        if self.state.data["Vérifications"]["Internes"].get("contraite_beton_els"):
            self.ui.inputVerifContrainte_beton.setText("Vérifiée")
            self.ui.inputVerifContrainte_beton.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerifContrainte_beton.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        if self.state.data["Vérifications"]["Internes"].get("contraite_acier_els"):
            self.ui.inputVerifContrainte_acier.setText("Vérifiée")
            self.ui.inputVerifContrainte_acier.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerifContrainte_acier.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if self.state.data["Vérifications"]["Internes"].get("fleche"):
            self.ui.inputVerifFleche.setText("Vérifiée")
            self.ui.inputVerifFleche.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerifFleche.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
        
        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)
        self.ui.boutonResusltatsContraintesELS.clicked.connect(self.open_resulats_contraintes)
        self.ui.boutonResulatsFleche.clicked.connect(self.open_resulats_fleche)
        self.ui.radioButton.toggled.connect(self.on_radio_selected)
        self.ui.radioButton_2.toggled.connect(self.on_radio_selected)
        
    def open_resulats_contraintes(self):
        type_mur = self.state.data["Géométrie"].get("type_mur") 
        if type_mur in ["Mur poids","Mur en T"] :
            dialog = LimitesContraintesELS_Mur_T_P_Dialog(state=self.state)
        elif type_mur in ["Mur en L"] :
            dialog = LimitesContraintesELS_Mur_L_Dialog(state=self.state)
        elif type_mur in ["Mur en T  avec contrefort"] :
            dialog = LimitesContraintesELS_Mur_T_Contrefort_Dialog(state=self.state)
    
        dialog.exec()
        
    def open_resulats_fleche(self):
        dialog = ResultatsFlecheDialog(state=self.state)
        dialog.exec()
    
    def on_radio_selected(self):
        radio = self.sender()
        if radio.isChecked():
            self.accept()
            self.callback(radio.text())
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = VerificationsInternesDialog()
    dialog.show()
    sys.exit(app.exec())
