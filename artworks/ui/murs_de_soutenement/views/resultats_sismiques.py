from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.resultats_sismiques import Ui_Dialog

class ResultatsSismiquesDialog(QDialog):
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
        dialog_icon.addFile("assets/icons-2x/document-task.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Resultats pour la vérification sismique")
    
    def init_from_state(self):
        NEd_asc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('N_ED-',0)
        NEd_desc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('N_ED+',0)
        VEd_asc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('V_ED-',0)
        VEd_desc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('V_ED+',0)
        MEd_asc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('M_ED-',0)
        MEd_desc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('M_ED+',0)
        Ed_asc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('Ed-',0)
        Ed_desc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('Ed+',0)
        Nmax = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('N_max',0)
        Nbar_asc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('N_bar-',0)
        Nbar_desc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('N_bar+',0)
        Vbar_asc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('V_bar-',0)
        Vbar_desc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('V_bar+',0)
        Mbar_asc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('M_bar-',0)
        Mbar_desc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('M_bar+',0)
        Fbar = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('F_bar',0)
        
        resultat_VS_asc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('res_VS_asc',0)
        resultat_VS_desc = self.state.data["Vérifications"]["Externes"]["resultats_sismiques"].get('res_VS_desc',0)

        
        self.ui.inputEd_asc.setText(str(Ed_asc))
        self.ui.inputEd_desc.setText(str(Ed_desc))
        self.ui.inputNEd_asc.setText(str(NEd_asc))
        self.ui.inputNEd_desc.setText(str(NEd_desc))
        self.ui.inputVEd_asc.setText(str(VEd_asc))
        self.ui.inputVEd_desc.setText(str(VEd_desc))
        self.ui.inputMEd_asc.setText(str(MEd_asc))
        self.ui.inputMEd_desc.setText(str(MEd_desc))
        self.ui.inputNmax.setText(str(Nmax))
        self.ui.inputNbar_asc.setText(str(Nbar_asc))
        self.ui.inputNbar_desc.setText(str(Nbar_desc))
        self.ui.inputVbar_asc.setText(str(Vbar_asc))
        self.ui.inputVbar_desc.setText(str(Vbar_desc))
        self.ui.inputMbar_asc.setText(str(Mbar_asc))
        self.ui.inputMbar_desc.setText(str(Mbar_desc))
        self.ui.inputFbar.setText(str(Fbar))
        self.ui.inputResultatVS_asc.setText(str(resultat_VS_asc))
        self.ui.inputResultatVS_desc.setText(str(resultat_VS_desc))

        
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)
    
    

    
        

    
