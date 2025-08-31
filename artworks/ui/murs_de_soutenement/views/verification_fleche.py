from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.verification_fleche import Ui_Dialog

class ResultatsFlecheDialog(QDialog):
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
        self.setWindowTitle("Resultats pour la vérification dde la flèche")
    
    def init_from_state(self):
        f_max = self.state.data["Ferraillage"]["Voile"].get('f_max',0)
        f_adm = self.state.data["Ferraillage"]["Voile"].get('f_adm',0)
        Mmax = self.state.data["Ferraillage"]["Voile"].get('M_max',0)
        Vmax = self.state.data["Ferraillage"]["Voile"].get('V_max',0)
        
        
        verif = f_max < f_adm
      
        self.ui.input_f.setText(str(f_max))
        self.ui.input_fadm.setText(str(f_adm))
        self.ui.input_fmax.setText(str(f_max))
        self.ui.inputMmax.setText(str(Mmax))
        self.ui.inputVmax.setText(str(Vmax))

        
        if verif :
            self.ui.inputMessageVerification.setText("Vérifiée")
            self.ui.inputMessageVerification.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputMessageVerification.setText("Non vérifiée")
            self.ui.inputMessageVerification.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
                   
        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)

    
        

    
