# from ui.dalots.ui_files.materiaux import Ui_Materiaux
from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer, Qt
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.parametres_sismiques import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state
from artworks.utils.validators import float_validator
from artworks.data.constants import *

class ParametresSismiquesDialog(QDialog):
    def __init__(self, manager=None,state=mur_soutenement_default_state, is_new_project=True):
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
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons/icone-seisme.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Paramètres sismiques")
    
    def init_from_state(self):
        if self.state.data["Paramètres sismiques"].get("agressivite"):
            self.ui.comboBoxAgressivite.setCurrentText(self.state.data["Paramètres sismiques"].get("agressivite"))
        
        if self.state.data["Paramètres sismiques"].get("classe_sol"):
            self.ui.comboBoxClasseDeSol.setCurrentText(self.state.data["Paramètres sismiques"].get("classe_sol"))
            
        if self.state.data["Paramètres sismiques"].get("categorie_importance"):
            self.ui.comboBoxCategorieImportance.setCurrentText(self.state.data["Paramètres sismiques"].get("categorie_importance"))
            
        if self.state.data["Paramètres sismiques"].get("mobilite"):
            self.ui.comboBoxMobilite.setCurrentText(self.state.data["Paramètres sismiques"].get("mobilite"))
        
        if self.state.data["Paramètres sismiques"].get("acceleration_reference"):
            self.ui.input_agr.setText(str(self.state.data["Paramètres sismiques"].get("acceleration_reference")))
        
        if self.state.data["Paramètres sismiques"].get("parametre_caracteristique_sol"):
            self.ui.inputS.setText(str(self.state.data["Paramètres sismiques"].get("parametre_caracteristique_sol")))
        
        if self.state.data["Paramètres sismiques"].get("coefficient_importance"):
            self.ui.inputCoefficientImportance.setText(str(self.state.data["Paramètres sismiques"].get("coefficient_importance")))
            
        if self.state.data["Paramètres sismiques"].get("facteur_r"):
            self.ui.inputFacteurR.setText(str(self.state.data["Paramètres sismiques"].get("facteur_r")))
            
        if self.state.data["Paramètres sismiques"].get("pas_de_dimensionnement_sismique"):
            self.ui.checkBoxSkipDimensionnementSismique.setCheckState(Qt.CheckState.Checked)
            self.skip_sismic_sizing(Qt.CheckState.Checked)

    def connect_slots(self):
        self.ui.comboBoxAgressivite.currentTextChanged.connect(self.update_agr)
        self.ui.comboBoxCategorieImportance.currentTextChanged.connect(self.update_coefficient_importance)
        self.ui.comboBoxClasseDeSol.currentTextChanged.connect(self.update_parametre_caracteristique_sol)
        self.ui.comboBoxMobilite.currentIndexChanged.connect(self.update_facteur_r)
        self.ui.checkBoxSkipDimensionnementSismique.checkStateChanged.connect(self.skip_sismic_sizing)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
    
    def update_agr(self,text):
        arr = {
            "Faible":0.7,
            "Modérée":1.1,
            "Moyenne":1.6,
            "Forte":3.0,
        }
        self.ui.input_agr.setText(str(arr[text]))
        
    def update_parametre_caracteristique_sol(self,text):
        arr = {
            'A':1,
            'B':1.35,
            'C':1.5,
            'D':1.6,
            'E':1.8,
            'S1':1.8,
            'S2':1.8,
        }
        self.ui.inputS.setText(str(arr[text]))
        
    def update_coefficient_importance(self,text):
        arr = {
            'I':0.8,
            'II':1,
            'III':1.2,
            'IV':1.4
        }
        self.ui.inputCoefficientImportance.setText(str(arr[text]))
        
    def update_facteur_r(self,index):
        if index == 0:
            self.ui.inputFacteurR.setText("2.0")
        elif index == 1:
            self.ui.inputFacteurR.setText("1.5")
        else:
            self.ui.inputFacteurR.setText("1.0")
        
    def skip_sismic_sizing(self, state):
        if state == Qt.CheckState.Checked :
            self.ui.groupBoxClassificationOuvrage.setEnabled(False)
            self.ui.groupBoxZoneImplantation.setEnabled(False)
        else:
            self.ui.groupBoxClassificationOuvrage.setEnabled(True)
            self.ui.groupBoxZoneImplantation.setEnabled(True)        
            
    def results(self):
        return {
            "agressivite": self.ui.comboBoxAgressivite.currentText(),
            "classe_sol": self.ui.comboBoxClasseDeSol.currentText(),
            "categorie_importance": self.ui.comboBoxCategorieImportance.currentText(),
            "mobilite": self.ui.comboBoxMobilite.currentText(),
            "acceleration_reference": float(self.ui.input_agr.text()),
            "parametre_caracteristique_sol": float(self.ui.inputS.text()),
            "coefficient_importance": float(self.ui.inputCoefficientImportance.text()),
            "facteur_r": float(self.ui.inputFacteurR.text()),
            "coefficient_partiel_modele": float(self.ui.inputCoefficientPartielDeModele.text()),
            "pas_de_dimensionnement_sismique": self.ui.checkBoxSkipDimensionnementSismique.checkState() == Qt.CheckState.Checked
        }
        
    def validate(self):
        if self.is_new_project:
            self.state.update("Paramètres sismiques",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
        self.manager.next()
        
    def end_validate(self):
        if self.is_new_project:
            self.state.update("Paramètres sismiques",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
    
    def go_previous(self):
        if self.is_new_project:
            self.state.update("Paramètres sismiques",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
        self.manager.previous()
        
        
    def closeEvent(self,event):        
        if self.is_new_project:
            self.state.update("Paramètres sismiques",self.results())
            self.accept()
            self.manager.next()
        else:
            self.restart_calcul_aciers()
            event.accept()
    
    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.boutonTerminer.setEnabled(False)
        else:
            self.ui.boutonTerminer.setEnabled(True)
            self.ui.boutonTerminer.setDefault(True)

    def start_calculs_sismiques(self):
        print("Démarrage des calculs sismiques")
    
    def restart_calcul_aciers(self):
        if self.ui.comboBoxAgressivite.currentText() != self.state.data["Paramètres sismiques"].get("agressivite") \
            or self.ui.comboBoxClasseDeSol.currentText() != self.state.data["Paramètres sismiques"].get("classe_sol") \
            or self.ui.comboBoxCategorieImportance.currentText() != self.state.data["Paramètres sismiques"].get("categorie_importance") \
            or self.ui.comboBoxMobilite.currentText() != self.state.data["Paramètres sismiques"].get("mobilite") : 
                self.state.update("Paramètres sismiques",self.results())
                QTimer.singleShot(1000, self.manager.parent.calcul_aciers) 
        else: 
            self.state.update("Paramètres sismiques",self.results())
        
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = ParametresSismiquesDialog()
    dialog.show()
    sys.exit(app.exec())
