from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.combinaisons_limite_excentrement import Ui_Dialog

class CombinaisonsLimiteExcentrementDialog(QDialog):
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
        self.setWindowTitle("Combinaisons pour la vérification de la limite d'excentrement")
    
    def init_from_state(self):
        Vd_u1 = self.state.data["Bilans"].get('Vd_le_u1',0)
        Vd_u2 = self.state.data["Bilans"].get('Vd_le_u2',0)
        Vd_s = self.state.data["Bilans"].get('Vd_le_s',0)
        Hd_u1 = self.state.data["Bilans"].get('Hd_le_u1',0)
        Hd_u2 = self.state.data["Bilans"].get('Hd_le_u2',0)
        Hd_s = self.state.data["Bilans"].get('Hd_le_s',0)
        Md_u1 = self.state.data["Bilans"].get('Md_le_u1',0)
        Md_u2 = self.state.data["Bilans"].get('Md_le_u2',0)
        Md_s = self.state.data["Bilans"].get('Md_le_s',0)


        ed_u1 = self.state.data["Bilans"]["resultat_le"].get('ed_u1',0)
        ed_u2 = self.state.data["Bilans"]["resultat_le"].get('ed_u2',0)
        ed_s = self.state.data["Bilans"]["resultat_le"].get('ed_s',0)
        ie_u1 = self.state.data["Bilans"]["resultat_le"].get('ie_u1',0)
        ie_u2 = self.state.data["Bilans"]["resultat_le"].get('ie_u2',0)
        ie_s = self.state.data["Bilans"]["resultat_le"].get('ie_s',0)
        
        verif_u1 = self.state.data["Bilans"]["resultat_le"].get('LEelu1',0)
        verif_u2 = self.state.data["Bilans"]["resultat_le"].get('LEelu2',0)
        verif_s = self.state.data["Bilans"]["resultat_le"].get('LEels',0)
        
        self.ui.inputVd_u1.setText(str(Vd_u1))
        self.ui.inputVd_u2.setText(str(Vd_u2))
        self.ui.inputVd_s.setText(str(Vd_s))
        self.ui.inputHd_u1.setText(str(Hd_u1))
        self.ui.inputHd_u2.setText(str(Hd_u2))
        self.ui.inputHd_s.setText(str(Hd_s))
        
        self.ui.input_ed_u1.setText(str(ed_u1))
        self.ui.input_ed_u2.setText(str(ed_u2))
        self.ui.input_ed_s.setText(str(ed_s))
        
        self.ui.input_ie_u1.setText(str(ie_u1))
        self.ui.input_ie_u2.setText(str(ie_u2))
        self.ui.input_ie_s.setText(str(ie_s))
        
        self.ui.inputMd_u1.setText(str(Md_u1))
        self.ui.inputMd_u2.setText(str(Md_u2))
        self.ui.inputMd_s.setText(str(Md_s))
        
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
            
        if verif_s :
            self.ui.inputVerif_s.setText("Oui")
            self.ui.inputVerif_s.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_s.setText("Non")
            self.ui.inputVerif_s.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)

    
        

    
