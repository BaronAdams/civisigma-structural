from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
from pathlib import Path
import sys
import re
import math
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.details_aciers_reels import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.utils.validators import float_validator
from artworks.state.main import mur_soutenement_default_state
from artworks.data.constants import *
from artworks.modules.ouvrages.murs_de_soutenement.calc_aciers_reels import conversion_acier

class DetailsAciersReelsDialog(QDialog):
    def __init__(self,title='A1', Ast=15.7, Asr=None, e=20):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        
        self.title = title
        self.Ast = Ast
        self.Asr = Asr
        self.e = e
        
        self.init_from_state() 
        self.set_dialog_title_and_icon()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons/concrete.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle(f"Details section aciers réelle {self.title}")
        self.ui.groupBox.setTitle(self.title)
    
    def init_from_state(self):
        print(self.Asr)
        if self.Asr :
            match = re.match(r"(\d*)HA(\d+)",self.Asr)
            n,d = match.group(1), match.group(2)
            self.ui.inputNbBarres.setText(n)
            self.ui.comboBox.setCurrentText(d)
            
            real_sec = int(n) * math.pi * (int(d)/10)**2 / 4
            self.ui.inputSectionReelle.setText(str(round(real_sec,2)))
            s = math.ceil(round((100/int(n)),2))
            self.ui.inputEspacement.setText(str(s))
        
    def connect_slots(self):
        self.ui.comboBox.currentTextChanged.connect(self.update_other_fields)
        self.ui.inputEspacement.textChanged.connect(self.update_background_esp)
        self.ui.boutonAppliquer.clicked.connect(self.apply)
            
    def get_selected_steel(self):
        if self.ui.comboBox.currentText() and self.ui.inputNbBarres.text():
            n,d = self.ui.inputNbBarres.text(),self.ui.comboBox.currentText()
            return n+"HA"+d
        else:
            return None
    
    
    def update_background_esp(self,text):
        val = float(text)
        if 2.5 > val or val > min(3*self.e,40):
            self.ui.inputEspacement.setStyleSheet("background-color: rgba(229, 0, 0,108)")
        else:
            self.ui.inputEspacement.setStyleSheet("background-color: rgba(0, 208, 0,108)")
        
    def update_other_fields(self,text):
        print(text)
        if text != None or text !="" :
            aciers_results = conversion_acier(Astheo= self.Ast,d=float(text),b=100)
            self.ui.inputEspacement.setText(str(aciers_results['espacement']))
            match = re.match(r"(\d*)HA(\d+)",aciers_results['res'])
            n= match.group(1)
            self.ui.inputNbBarres.setText(n)
            self.ui.inputSectionReelle.setText(str(aciers_results['As,réel']))
        
    def apply(self):
        if not self.ui.comboBox.currentText():
            QMessageBox.warning(self, "Erreur", "Veuillez choisir un diamètre pour les aciers")
            return
        
        if self.ui.inputEspacement.text():
            val = float(self.ui.inputEspacement.text())
            if 2.5 > val or val > min(3*self.e,40):
                QMessageBox.warning(self, "Erreur", "L'espacement entre les barres d'acier n'est pas correcte! Veuillez modifier le diamètre des aciers")
                return
        self.accept()
        
        
    def closeEvent(self,event):
        if not self.ui.comboBox.currentText():
            QMessageBox.warning(self, "Erreur", "Veuillez choisir un diamètre pour les aciers")
            event.ignore()
            return
        
        if self.ui.inputEspacement.text():
            val = float(self.ui.inputEspacement.text())
            if 2.5 > val or val > min(3*self.e,40):
                QMessageBox.warning(self, "Erreur", "L'espacement entre les barres d'acier n'est pas correcte! Veuillez modifier le diamètre des aciers")
                event.ignore()
                return
        self.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = DetailsAciersReelsDialog(Asr=None, e=20)
    dialog.show()
    sys.exit(app.exec())
