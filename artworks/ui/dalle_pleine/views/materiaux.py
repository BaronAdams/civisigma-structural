from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path

current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent))
from artworks.ui.dalle_pleine.generated.materiaux import Ui_Dialog
sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import dalle_pleine_default_state
from artworks.utils.validators import float_validator
from artworks.data.constants import *

class MateriauxDialog(QDialog):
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
        self.hide_show_palier_widgets()
        self.init_validators()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/concrete.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Matériaux")
    
    def hide_show_palier_widgets(self):
        classe_exposition = self.state.data["Matériaux"].get("classe_exposition") if self.state.data["Matériaux"].get("classe_exposition") else self.ui.comboBoxClasseExposition.currentText()
        if "D" in classe_exposition or "F" in classe_exposition or "S" in classe_exposition :
            self.ui.labelDiagrammePalier.show()
            self.ui.comboBoxDiagrammePalier.show()
        else:
            self.ui.labelDiagrammePalier.hide()
            self.ui.comboBoxDiagrammePalier.hide()
    
    def init_from_state(self):
        if self.state.data["Matériaux"].get("classe_exposition"):
            self.ui.comboBoxClasseExposition.setCurrentText(self.state.data["Matériaux"].get("classe_exposition"))
        
        if self.state.data["Matériaux"].get("classe_ciment"):
            self.ui.comboBoxClasseCiment.setCurrentText(self.state.data["Matériaux"].get("classe_ciment"))
            
        if self.state.data["Matériaux"].get("dosage_ciment"):
            self.ui.inputDosageCiment.setText(str(self.state.data["Matériaux"].get("dosage_ciment")))
        
        if self.state.data["Matériaux"].get("classe_beton"):
            self.ui.comboBoxClasseBeton.setCurrentText(self.state.data["Matériaux"].get("classe_beton"))
            
        if self.state.data["Matériaux"].get("type_acier"):
            self.ui.comboBoxTypeAcier.setCurrentText(self.state.data["Matériaux"].get("type_acier"))
        
        if self.state.data["Matériaux"].get("diagramme_palier_acier"):
            palier = self.state.data["Matériaux"].get("diagramme_palier_acier")
            if palier == "I":
                self.ui.comboBoxDiagrammePalier.setCurrentText("Incliné")
            elif palier == "H":
                self.ui.comboBoxDiagrammePalier.setCurrentText("Horizontal")
            
        if self.state.data["Matériaux"].get("type_grave"):
            self.ui.comboBoxTypeGrave.setCurrentText(self.state.data["Matériaux"].get("type_grave"))
            
        if self.state.data["Matériaux"].get("diametre_gros_grain"):
            self.ui.inputDiametreGrosGrain.setText(str(self.state.data["Matériaux"].get("diametre_gros_grain")))
        
        if self.state.data["Matériaux"].get("classe_structurale"):
            self.ui.comboBoxClasseStructurale.setCurrentText(self.state.data["Matériaux"].get("classe_structurale"))
        
        if self.state.data["Matériaux"].get("classe_acier"):
            self.ui.comboBoxClasseAcier.setCurrentText(self.state.data["Matériaux"].get("classe_acier"))
        
        if self.state.data["Matériaux"].get("fc28"):
            self.ui.inputResistanceBeton.setText(str(self.state.data["Matériaux"].get("fc28")))
        
        if self.state.data["Matériaux"].get("diametre_barre"):
            self.ui.inputDiametreBarre.setText(str(self.state.data["Matériaux"].get("diametre_barre")))
        
        if self.state.data["Matériaux"].get("c_min_dur"):
            self.ui.inputCminDur.setText(str(self.state.data["Matériaux"].get("c_min_dur")))
            
        if self.state.data["Matériaux"].get("c_nom"):
            self.ui.inputCnom.setText(str(self.state.data["Matériaux"].get("c_nom")))

    def init_validators(self):
        self.ui.inputDiametreBarre.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.comboBoxClasseBeton.currentTextChanged.connect(self.update_fc28)
        self.ui.comboBoxClasseStructurale.currentTextChanged.connect(self.update_c_min_dur_by_S)
        self.ui.comboBoxClasseExposition.currentTextChanged.connect(self.update_c_min_dur_by_XC)
        self.ui.inputDiametreBarre.textChanged.connect(self.update_c_nom_by_c_min_b)
        self.ui.inputCminDur.textChanged.connect(self.update_c_nom_by_c_min_dur)
        self.ui.comboBoxTypeGrave.currentIndexChanged.connect(self.update_diametre_gros_grain)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
    
    def update_fc28(self,text):
        self.ui.inputResistanceBeton.setText(str(fc_28[text]))
        
    def update_c_min_dur_by_S(self,text):
        self.ui.inputCminDur.setText(str(c_min_dur[text][self.ui.comboBoxClasseExposition.currentText()]))
        
    def update_c_min_dur_by_XC(self,text):
        self.ui.inputCminDur.setText(str(c_min_dur[self.ui.comboBoxClasseStructurale.currentText()][text]))
        self.hide_show_palier_widgets()
        
    def update_c_nom_by_c_min_b(self,text):
        val = max(float(text),float(self.ui.inputCminDur.text()),10) + 10
        self.ui.inputCnom.setText(str(val))
        
    def update_c_nom_by_c_min_dur(self,text):
        val = max(float(self.ui.inputDiametreBarre.text()),float(text),10) + 10
        self.ui.inputCnom.setText(str(val))
        
    def update_diametre_gros_grain(self,index):
        if index == 0:
            self.ui.inputDiametreGrosGrain.setText("15")
        else:
            self.ui.inputDiametreGrosGrain.setText("25")
            
    def results(self):
        return {
            "classe_exposition": self.ui.comboBoxClasseExposition.currentText(),
            "classe_beton": self.ui.comboBoxClasseBeton.currentText(),
            "classe_ciment": self.ui.comboBoxClasseCiment.currentText(),
            "dosage_ciment": float(self.ui.inputDosageCiment.text()),
            "type_acier": self.ui.comboBoxTypeAcier.currentText(),
            "classe_acier": self.ui.comboBoxClasseAcier.currentText(),
            "diagramme_palier_acier": self.ui.comboBoxDiagrammePalier.currentText()[0],
            "type_grave": self.ui.comboBoxTypeGrave.currentText(),
            "diametre_gros_grain": float(self.ui.inputDiametreGrosGrain.text()),
            "classe_structurale": self.ui.comboBoxClasseStructurale.currentText(),
            "fc28": float(self.ui.inputResistanceBeton.text()),
            "diametre_barre": float(self.ui.inputDiametreBarre.text()),
            "c_min_dur": float(self.ui.inputCminDur.text()) if self.ui.inputCminDur.text() else None,
            "c_nom": float(self.ui.inputCnom.text()),
        }
        
    def validate(self):
        if not self.ui.inputDiametreBarre.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez préciser le diamètre d'une barre d'acier")
            return
        
        self.state.update("Matériaux",self.results())
        self.accept()
        self.manager.next()
        
    def end_validate(self):
        if not self.ui.inputDiametreBarre.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez préciser le diamètre d'une barre d'acier")
            return
        
        self.state.update("Matériaux",self.results())
        self.accept()
        
    def closeEvent(self,event):
        if not self.ui.inputDiametreBarre.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez préciser le diamètre d'une barre d'acier")
            event.ignore()
            return
        
        self.state.update("Matériaux",self.results())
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
    dialog = MateriauxDialog()
    dialog.show()
    sys.exit(app.exec())
