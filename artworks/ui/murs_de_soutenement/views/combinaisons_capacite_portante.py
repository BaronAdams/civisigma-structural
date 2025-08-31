from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.combinaisons_capacite_portante import Ui_Dialog

class CombinaisonsCapacitePortanteDialog(QDialog):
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
        self.setWindowTitle("Combinaisons pour la vérification de la capacité portante")
    
    def init_from_state(self):
        Vd_u1 = self.state.data["Bilans"].get('Vd_cp_u1',0)
        Vd_u2 = self.state.data["Bilans"].get('Vd_cp_u2',0)
        Vd_s = self.state.data["Bilans"].get('Vd_cp_s',0)
        Hd_u1 = self.state.data["Bilans"].get('Hd_cp_u1',0)
        Hd_u2 = self.state.data["Bilans"].get('Hd_cp_u2',0)
        Hd_s = self.state.data["Bilans"].get('Hd_cp_s',0)

        Ro = self.state.data["Bilans"]["resultat_cp"].get('Ro',0)
        q_net_u1 = self.state.data["Bilans"]["resultat_cp"].get('q_net_u1',0)
        q_net_u2 = self.state.data["Bilans"]["resultat_cp"].get('q_net_u2',0)
        q_net_s = self.state.data["Bilans"]["resultat_cp"].get('q_net_s',0)
        Rvd_u1 = self.state.data["Bilans"]["resultat_cp"].get('R_vd_u1',0)
        Rvd_u2 = self.state.data["Bilans"]["resultat_cp"].get('R_vd_u2',0)
        Rvd_s = self.state.data["Bilans"]["resultat_cp"].get('R_vd_s',0)
        
        verif_u1 = self.state.data["Bilans"]["resultat_cp"].get('VNP_u1',0)
        verif_u2 = self.state.data["Bilans"]["resultat_cp"].get('VNP_u2',0)
        verif_s = self.state.data["Bilans"]["resultat_cp"].get('VNP_e',0)
        
        self.ui.inputVd_u1.setText(str(Vd_u1))
        self.ui.inputVd_u2.setText(str(Vd_u2))
        self.ui.inputVd_s.setText(str(Vd_s))
        self.ui.inputHd_u1.setText(str(Hd_u1))
        self.ui.inputHd_u2.setText(str(Hd_u2))
        self.ui.inputHd_s.setText(str(Hd_s))
        
        self.ui.input_q_net_u1.setText(str(q_net_u1))
        self.ui.input_q_net_u2.setText(str(q_net_u2))
        self.ui.input_q_net_s.setText(str(q_net_s))
        
        self.ui.input_Vd_Ro_u1.setText(str(round(Vd_u1 - Ro,2)))
        self.ui.input_Vd_Ro_u2.setText(str(round(Vd_u2 - Ro,2)))
        self.ui.input_Vd_Ro_s.setText(str(round(Vd_s - Ro,2)))
        
        self.ui.input_Rvd_u1.setText(str(Rvd_u1))
        self.ui.input_Rvd_u2.setText(str(Rvd_u2))
        self.ui.input_Rvd_s.setText(str(Rvd_s))
        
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
    
    
    
        

    
