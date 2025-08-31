from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.combinaisons_non_glissement import Ui_Dialog

class CombinaisonsNonGlissementDialog(QDialog):
    def __init__(self, state):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        
        self.state = state
        
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.connect_slots()
        
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons-2x/document-task.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Combinaisons pour la vérification du non glissement")
    
    def init_from_state(self):
        Vd_u1 = self.state.data["Bilans"].get('Vd_gl_u1',0)
        Vd_u2 = self.state.data["Bilans"].get('Vd_gl_u2',0)
        Hd_u1 = self.state.data["Bilans"].get('Hd_gl_u1',0)
        Hd_u2 = self.state.data["Bilans"].get('Hd_gl_u2',0)

        Rhd_u1 = self.state.data["Bilans"]["resultat_gl1"].get('Rhd',0)
        Rpd_u1 = self.state.data["Bilans"]["resultat_gl1"].get('Rpd',0)
        Rhd_u2 = self.state.data["Bilans"]["resultat_gl2"].get('Rhd',0)
        Rpd_u2 = self.state.data["Bilans"]["resultat_gl2"].get('Rpd',0)

        
        verif_u1 = self.state.data["Bilans"]["resultat_gl1"].get('Condition de non glissement',0)
        verif_u2 = self.state.data["Bilans"]["resultat_gl2"].get('Condition de non glissement',0)
        
        self.ui.inputVd_u1.setText(str(Vd_u1))
        self.ui.inputVd_u2.setText(str(Vd_u2))
        self.ui.inputHd_u1.setText(str(Hd_u1))
        self.ui.inputHd_u2.setText(str(Hd_u2))
        
        self.ui.inputRhd_u1.setText(str(Rhd_u1))
        self.ui.inputRhd_u2.setText(str(Rhd_u2))
        self.ui.inputRpd_u1.setText(str(Rpd_u1))
        self.ui.inputRpd_u2.setText(str(Rpd_u2))
        
        
        if verif_u1 :
            self.ui.inputVerif_u1.setText("Oui")
            self.ui.inputVerif_u1.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_u1.setText("Non")
            self.ui.inputVerif_u1.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if verif_u2 :
            self.ui.inputVerif_u2.setText("Oui")
            self.ui.inputVerif_u2.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_u2.setText("Non")
            self.ui.inputVerif_u2.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)
    
    
    
        

    
