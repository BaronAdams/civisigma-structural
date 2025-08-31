from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.limites_contraintes_els_mur_t_contrefort import Ui_Dialog

class LimitesContraintesELS_Mur_T_Contrefort_Dialog(QDialog):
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
        self.setWindowTitle("Resultats pour la vérification des contraintes à l'ELS")
    
    def init_from_state(self):
        sigma_c_adm = self.state.data["Ferraillage"]["Voile"].get('sigma_c_adm',0)
        sigma_s_adm = self.state.data["Ferraillage"]["Voile"].get('sigma_s_adm',0)
        
        sigma_c_max_S1 = self.state.data["Ferraillage"]["Voile"].get('sigma_c1',0)
        sigma_c_max_S2 = self.state.data["Ferraillage"]["Semelle"].get('sigma_c2',0)
        sigma_c_max_S3 = self.state.data["Ferraillage"]["Semelle"].get('sigma_c3',0)
        sigma_c_max_S4 = self.state.data["Ferraillage"]["Voile"].get('sigma_c4',0)
        sigma_c_max_S5 = self.state.data["Ferraillage"]["Voile"].get('sigma_c5',0)
        sigma_c_max_S6 = self.state.data["Ferraillage"]["Voile"].get('sigma_c6',0)
        sigma_c_max_S7 = self.state.data["Ferraillage"]["Contrefort"].get('sigma_c7',0)
        
        sigma_s_max_S1 = self.state.data["Ferraillage"]["Voile"].get('sigma_s1',0)
        sigma_s_max_S2 = self.state.data["Ferraillage"]["Semelle"].get('sigma_s2',0)
        sigma_s_max_S3 = self.state.data["Ferraillage"]["Semelle"].get('sigma_s3',0)
        sigma_s_max_S4 = self.state.data["Ferraillage"]["Voile"].get('sigma_s4',0)
        sigma_s_max_S5 = self.state.data["Ferraillage"]["Voile"].get('sigma_s5',0)
        sigma_s_max_S6 = self.state.data["Ferraillage"]["Voile"].get('sigma_s6',0)
        sigma_s_max_S7 = self.state.data["Ferraillage"]["Contrefort"].get('sigma_s7',0)
        
        
        verif_u1 = sigma_c_max_S1 < sigma_c_adm and sigma_s_max_S1 < sigma_s_adm
        verif_u2 = sigma_c_max_S2 < sigma_c_adm and sigma_s_max_S2 < sigma_s_adm
        verif_u3 = sigma_c_max_S3 < sigma_c_adm and sigma_s_max_S3 < sigma_s_adm
        verif_u4 = sigma_c_max_S4 < sigma_c_adm and sigma_s_max_S4 < sigma_s_adm
        verif_u5 = sigma_c_max_S5 < sigma_c_adm and sigma_s_max_S5 < sigma_s_adm
        verif_u6 = sigma_c_max_S6 < sigma_c_adm and sigma_s_max_S6 < sigma_s_adm
        verif_u7 = sigma_c_max_S7 < sigma_c_adm and sigma_s_max_S7 < sigma_s_adm
      
        
        self.ui.input_sigma_cadm.setText(str(sigma_c_adm))
        self.ui.input_sigma_sadm.setText(str(sigma_s_adm))
        
        self.ui.input_sigma_cmax_S1.setText(str(sigma_c_max_S1))
        self.ui.input_sigma_cmax_S2.setText(str(sigma_c_max_S2))
        self.ui.input_sigma_cmax_S3.setText(str(sigma_c_max_S3))
        self.ui.input_sigma_cmax_S4.setText(str(sigma_c_max_S4))
        self.ui.input_sigma_cmax_S5.setText(str(sigma_c_max_S5))
        self.ui.input_sigma_cmax_S6.setText(str(sigma_c_max_S6))
        self.ui.input_sigma_cmax_S7.setText(str(sigma_c_max_S7))
        
        self.ui.input_sigma_smax_S1.setText(str(sigma_s_max_S1))
        self.ui.input_sigma_smax_S2.setText(str(sigma_s_max_S2))
        self.ui.input_sigma_smax_S3.setText(str(sigma_s_max_S3))
        self.ui.input_sigma_smax_S4.setText(str(sigma_s_max_S4))
        self.ui.input_sigma_smax_S5.setText(str(sigma_s_max_S5))
        self.ui.input_sigma_smax_S6.setText(str(sigma_s_max_S6))
        self.ui.input_sigma_smax_S7.setText(str(sigma_s_max_S7))

        
        if verif_u1 :
            self.ui.inputVerif_S1.setText("Vérifiée")
            self.ui.inputVerif_S1.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_S1.setText("Non vérifiée")
            self.ui.inputVerif_S1.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if verif_u2 :
            self.ui.inputVerif_S2.setText("Vérifiée")
            self.ui.inputVerif_S2.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_S2.setText("Non vérifiée")
            self.ui.inputVerif_S2.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if verif_u3 :
            self.ui.inputVerif_S3.setText("Vérifiée")
            self.ui.inputVerif_S3.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_S3.setText("Non vérifiée")
            self.ui.inputVerif_S3.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if verif_u4 :
            self.ui.inputVerif_S4.setText("Vérifiée")
            self.ui.inputVerif_S4.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_S4.setText("Non vérifiée")
            self.ui.inputVerif_S4.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if verif_u5 :
            self.ui.inputVerif_S5.setText("Vérifiée")
            self.ui.inputVerif_S5.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_S5.setText("Non vérifiée")
            self.ui.inputVerif_S5.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
            
        if verif_u6 :
            self.ui.inputVerif_S6.setText("Vérifiée")
            self.ui.inputVerif_S6.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_S6.setText("Non vérifiée")
            self.ui.inputVerif_S6.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
                   
        if verif_u7 :
            self.ui.inputVerif_S7.setText("Vérifiée")
            self.ui.inputVerif_S7.setStyleSheet("background-color: rgb(59, 172, 10);")
        else:
            self.ui.inputVerif_S7.setText("Non vérifiée")
            self.ui.inputVerif_S7.setStyleSheet("background-color: rgba(255, 78, 55, 193);")
                   
        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)

    
        

    
