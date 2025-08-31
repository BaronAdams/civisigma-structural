from PySide6.QtWidgets import QDialog
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.combinaisons_tassement import Ui_Dialog

class CombinaisonsTassementDialog(QDialog):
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
        self.setWindowTitle("Combinaisons pour la vérification au tassement")
    
    def init_from_state(self):
        Vd_s = self.state.data["Bilans"].get('Vd_tassement_s',0)

        q_prime = self.state.data["Bilans"]["res_tassement"].get('q_prime',0)
        sigma_primevo = self.state.data["Bilans"]["res_tassement"].get('sigma_primevo',0)
        Ec = self.state.data["Bilans"]["res_tassement"].get('Ec',0)
        Ed = self.state.data["Bilans"]["res_tassement"].get('Ed',0)
        Sc = self.state.data["Bilans"]["res_tassement"].get('Sc',0)
        Sd = self.state.data["Bilans"]["res_tassement"].get('Sd',0)
        Sf = self.state.data["Bilans"]["res_tassement"].get('Sf',0)
        VT_s = self.state.data["Bilans"]["res_tassement"].get('VT_s',0)
        lambda_d = self.state.data["Bilans"]["res_tassement"].get('lambda_d',0)
        lambda_c = self.state.data["Bilans"]["res_tassement"].get('lambda_c',0)


        
        self.ui.inputVd_s.setText(str(Vd_s))
        
        self.ui.input_q_prime.setText(str(q_prime))
        self.ui.input_sigma_prime_Vo.setText(str(sigma_primevo))
        self.ui.inputEc.setText(str(Ec))
        self.ui.inputEd.setText(str(Ed))
        self.ui.inputSc.setText(str(Sc))
        self.ui.inputSd.setText(str(Sd))
        self.ui.inputSf.setText(str(Sf))
        self.ui.input_Lamda_c.setText(str(lambda_c))
        self.ui.input_Lamda_d.setText(str(lambda_d))
        
        
        if VT_s :
            self.ui.inputSf.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputSf.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
            
        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)
    
    
    
        

    
