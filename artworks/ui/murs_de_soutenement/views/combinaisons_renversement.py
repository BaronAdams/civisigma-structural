from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.combinaisons_renversement import Ui_Dialog

class CombinaisonsRenversementDialog(QDialog):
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
        dialog_icon.addFile("icons/document-task.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Combinaisons pour la vérification au renversement")
    
    def init_from_state(self):
        Mstb_u1 = self.state.data["Bilans"]["moments_renversement"].get('Mstb_u1',0)
        Mdstb_u1 = self.state.data["Bilans"]["moments_renversement"].get('Mdstb_u1',0)
        Mstb_u2 = self.state.data["Bilans"]["moments_renversement"].get('Mstb_u2',0)
    
        Mdstb_u2 = self.state.data["Bilans"]["moments_renversement"].get('Mdstb_u2',0)
        Mstb_s = self.state.data["Bilans"]["moments_renversement"].get('Mstb_s',0)
        Mdstb_s = self.state.data["Bilans"]["moments_renversement"].get('Mdstb_s',0)
        
        
        verif_u1 = self.state.data["Bilans"]["resultat_renv"].get('VR_u1',0)
        verif_u2 = self.state.data["Bilans"]["resultat_renv"].get('VR_u2',0)
        verif_s = self.state.data["Bilans"]["resultat_renv"].get('VR_s',0)
        
        self.ui.inputMdstb_s.setText(str(Mdstb_s))
        self.ui.inputMdstb_u1.setText(str(Mdstb_u1))
        self.ui.inputMdstb_u2.setText(str(Mdstb_u2))
        self.ui.inputMstb_s.setText(str(Mstb_s))
        self.ui.inputMstb_u1.setText(str(Mstb_u1))
        self.ui.inputMstb_u2.setText(str(Mstb_u2))
        
        if verif_u1 :
            self.ui.inputVerif_u1.setText("Vérifiée")
            self.ui.inputVerif_u1.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_u1.setText("Non vérifiée")
            self.ui.inputVerif_u1.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if verif_u2 :
            self.ui.inputVerif_u2.setText("Vérifiée")
            self.ui.inputVerif_u2.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_u2.setText("Non vérifiée")
            self.ui.inputVerif_u2.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if verif_s :
            self.ui.inputVerif_s.setText("Vérifiée")
            self.ui.inputVerif_s.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_s.setText("Non vérifiée")
            self.ui.inputVerif_s.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)
    
    
    
        

