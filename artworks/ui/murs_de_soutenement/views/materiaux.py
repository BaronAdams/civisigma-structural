from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.materiaux import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state
from artworks.utils.validators import float_validator
from artworks.data.constants import *

class MateriauxDialog(QDialog):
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
        self.init_validators()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons/concrete.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Matériaux")
    
    def init_from_state(self):
        if self.state.data["Matériaux"].get("classe_exposition") != None:
            self.ui.comboBoxClasseExposition.setCurrentText(self.state.data["Matériaux"].get("classe_exposition"))
        
        if self.state.data["Matériaux"].get("classe_beton") != None:
            self.ui.comboBoxClasseBeton.setCurrentText(self.state.data["Matériaux"].get("classe_beton"))
            
        if self.state.data["Matériaux"].get("type_acier") != None:
            self.ui.comboBoxTypeAcier.setCurrentText(self.state.data["Matériaux"].get("type_acier"))
            
        if self.state.data["Matériaux"].get("classe_structurale") != None:
            self.ui.comboBoxClasseStructurale.setCurrentText(self.state.data["Matériaux"].get("classe_structurale"))
        
        if self.state.data["Matériaux"].get("contrainte_acier") != None:
            self.ui.comboBoxContrainteAcier.setCurrentText(str(self.state.data["Matériaux"].get("contrainte_acier")))
            
        if self.state.data["Matériaux"].get("conditions_de_realisation") != None:
            self.ui.comboBoxCDR.setCurrentText(str(self.state.data["Matériaux"].get("conditions_de_realisation")))
        
        if self.state.data["Matériaux"].get("fc28") != None:
            self.ui.inputResistanceBeton.setText(str(self.state.data["Matériaux"].get("fc28")))
        
        if self.state.data["Matériaux"].get("diametre_barre") != None:
            self.ui.inputDiametreBarre.setText(str(self.state.data["Matériaux"].get("diametre_barre")))
            
        if self.state.data["Matériaux"].get("fissuration"):
            self.ui.comboBoxFissuration.setCurrentText("Maitrisé")
        
        if self.state.data["Matériaux"].get("c_min_dur") != None:
            self.ui.inputCminDur.setText(str(self.state.data["Matériaux"].get("c_min_dur")))
            
        if self.state.data["Matériaux"].get("c_nom") != None:
            self.ui.inputCnom.setText(str(self.state.data["Matériaux"].get("c_nom")))

    def init_validators(self):
        self.ui.inputDiametreBarre.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.comboBoxClasseBeton.currentTextChanged.connect(self.update_fc28)
        self.ui.comboBoxClasseStructurale.currentTextChanged.connect(self.update_c_min_dur_by_S)
        self.ui.comboBoxClasseExposition.currentTextChanged.connect(self.update_c_min_dur_by_XC)
        self.ui.inputDiametreBarre.textChanged.connect(self.update_c_nom_by_c_min_b)
        self.ui.inputCminDur.textChanged.connect(self.update_c_nom_by_c_min_dur)
        self.ui.comboBoxTypeAcier.currentIndexChanged.connect(self.update_steel_constraint)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
    
    def update_fc28(self,text):
        self.ui.inputResistanceBeton.setText(str(fc_28[text]))
        
    def update_c_min_dur_by_S(self,text):
        self.ui.inputCminDur.setText(str(c_min_dur[text][self.ui.comboBoxClasseExposition.currentText()]))
        
    def update_c_min_dur_by_XC(self,text):
        self.ui.inputCminDur.setText(str(c_min_dur[self.ui.comboBoxClasseStructurale.currentText()][text]))
        
    def update_c_nom_by_c_min_b(self,text):
        val = max(float(text),float(self.ui.inputCminDur.text()),10) + 10
        self.ui.inputCnom.setText(str(val))
        
    def update_c_nom_by_c_min_dur(self,text):
        val = max(float(self.ui.inputDiametreBarre.text()),float(text),10) + 10
        self.ui.inputCnom.setText(str(val))
        
    def update_steel_constraint(self,index):
        if index == 0:
            self.ui.comboBoxContrainteAcier.setItemText(0, "400")
            self.ui.comboBoxContrainteAcier.setItemText(1, "500")
        else:
            self.ui.comboBoxContrainteAcier.setItemText(0, "215")
            self.ui.comboBoxContrainteAcier.setItemText(1, "235")
            
    def results(self):
        return {
            "classe_exposition": self.ui.comboBoxClasseExposition.currentText(),
            "classe_ductilite": self.ui.comboBoxClasseDuctilite.currentText(),
            "classe_beton": self.ui.comboBoxClasseBeton.currentText(),
            "type_acier": self.ui.comboBoxTypeAcier.currentText(),
            "classe_structurale": self.ui.comboBoxClasseStructurale.currentText(),
            "contrainte_acier": int(self.ui.comboBoxContrainteAcier.currentText()),
            "fc28": float(self.ui.inputResistanceBeton.text()),
            "diametre_barre": float(self.ui.inputDiametreBarre.text()),
            "c_min_dur": float(self.ui.inputCminDur.text()) if self.ui.inputCminDur.text() else None,
            "c_nom": float(self.ui.inputCnom.text()),
            "fissuration": 1 if self.ui.comboBoxFissuration.currentText() == "Maitrisé" else 0,
            "conditions_de_realisation": self.ui.comboBoxCDR.currentText()
        }
        
    def validate(self):
        if not self.ui.inputDiametreBarre.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez préciser le diamètre d'une barre d'acier")
            return
        
        if self.is_new_project:
            self.state.update("Matériaux",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
        self.manager.next()
        
    def end_validate(self):
        if not self.ui.inputDiametreBarre.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez préciser le diamètre d'une barre d'acier")
            return
        
        if self.is_new_project:
            self.state.update("Matériaux",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
    
    def go_previous(self):
        if self.is_new_project:
            self.state.update("Matériaux",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
        self.manager.previous()
        
        
    def closeEvent(self,event):
        if not self.ui.inputDiametreBarre.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez préciser le diamètre d'une barre d'acier")
            event.ignore()
            return
        
        if self.is_new_project:
            self.state.update("Matériaux",self.results())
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

    def restart_calcul_aciers(self):
        if self.ui.comboBoxClasseDuctilite.currentText() != self.state.data["Matériaux"].get("classe_ductilite") \
            or self.ui.comboBoxCDR.currentText() != self.state.data["Matériaux"].get("conditions_de_realisation") \
            or int(self.ui.comboBoxContrainteAcier.currentText()) != self.state.data["Matériaux"].get("contrainte_acier") \
            or float(self.ui.inputResistanceBeton.text()) != self.state.data["Matériaux"].get("fc28") \
            or float(self.ui.inputDiametreBarre.text()) != self.state.data["Matériaux"].get("diametre_barre") \
            or float(self.ui.inputCnom.text()) != self.state.data["Matériaux"].get("c_nom") : 
                self.state.update("Matériaux",self.results())
                QTimer.singleShot(1000, self.manager.parent.calcul_aciers) 
        else: 
            self.state.update("Matériaux",self.results())
        
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = MateriauxDialog()
    dialog.show()
    sys.exit(app.exec())
