# from ui.dalots.ui_files.materiaux import Ui_Materiaux
from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.bilans_mur_T_contrefort import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state
from artworks.utils.validators import float_validator
from artworks.data.constants import *

class BilansMurTContrefortDialog(QDialog):
    def __init__(self, manager=None,state=mur_soutenement_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
            
        self.state = state
        self.is_new_project = is_new_project
        self.manager = manager
            
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons-2x/document-text.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Bilans Mur en T avec contrefort")
    
    def connect_slots(self):
        self.ui.boutonTerminer.clicked.connect(self.accept)
    
    def init_from_state(self):
        profondeur = self.state.data["Géométrie"].get("distance_axe_contrefort") + self.state.data["Géométrie"].get("epaisseur_contrefort")
        self.ui.label_8.setText(f"Profondeur {profondeur} m")
        W1_EV = self.state.data["Bilans"].get("W1",0)
        W2_EV = self.state.data["Bilans"].get("W2",0)
        W3_EV = self.state.data["Bilans"].get("W3",0)
        W4_EV = self.state.data["Bilans"].get("W4",0)
        W5_EV = self.state.data["Bilans"].get("W5",0)
        W6_EV = self.state.data["Bilans"].get("W6",0)
        W7_EV = self.state.data["Bilans"].get("W7",0)
        W8_EV = self.state.data["Bilans"].get("W8",0)
        Weau_EV = self.state.data["Bilans"].get("Weau",0)
        Pav_EV = self.state.data["Bilans"].get("Pav",0)
        Pph_EV = self.state.data["Bilans"].get("Pph",0)
        Wq1_EV = self.state.data["Bilans"].get("Wq1",0)
        Wp1_EV = self.state.data["Bilans"].get("Wp1",0)
        Wq_EV = self.state.data["Bilans"].get("Wq",0)
        Wp_EV = self.state.data["Bilans"].get("Wp",0)
        
        
        W1_EH = 0
        W2_EH = 0
        W3_EH = 0
        W4_EH = 0
        W5_EH = 0
        W6_EH = 0
        W7_EH = 0
        W8_EH = 0
        Weau_EH = 0
        Pav_EH = 0
        Pph_EH = 0
        Wq1_EH = 0
        Wp1_EH = 0
        Wq_EH = 0
        Wp_EH = 0

        
        W1_BLO = self.state.data["Bilans"].get("x1",0)
        W2_BLO = self.state.data["Bilans"].get("x2",0)
        W3_BLO = self.state.data["Bilans"].get("x3",0)
        W4_BLO = self.state.data["Bilans"].get("x4",0)
        W5_BLO = self.state.data["Bilans"].get("x5",0)
        W6_BLO = self.state.data["Bilans"].get("x6",0)
        W7_BLO = self.state.data["Bilans"].get("x7",0)
        W8_BLO = self.state.data["Bilans"].get("x8",0)
        Weau_BLO = self.state.data["Bilans"].get("xWeau",0)
        Pav_BLO = self.state.data["Bilans"].get("xpav",0)
        Pph_BLO = self.state.data["Bilans"].get("xpph",0)
        Wq1_BLO = self.state.data["Bilans"].get("xWq1",0)
        Wp1_BLO = self.state.data["Bilans"].get("xWp1",0)
        Wq_BLO = self.state.data["Bilans"].get("xWq",0)
        Wp_BLO = self.state.data["Bilans"].get("xWp",0)
        
        
        W1_MO = self.state.data["Bilans"].get("Mx1",0)
        W2_MO = self.state.data["Bilans"].get("Mx2",0)
        W3_MO = self.state.data["Bilans"].get("Mx3",0)
        W4_MO = self.state.data["Bilans"].get("Mx4",0)
        W5_MO = self.state.data["Bilans"].get("Mx5",0)
        W6_MO = self.state.data["Bilans"].get("Mx6",0)
        W7_MO = self.state.data["Bilans"].get("Mx7",0)
        W8_MO = self.state.data["Bilans"].get("Mx8",0)
        Weau_MO = self.state.data["Bilans"].get("MxWeau",0)
        Pav_MO = self.state.data["Bilans"].get("Mxpav",0)
        Pph_MO = self.state.data["Bilans"].get("Mxpph",0)
        Wq1_MO = self.state.data["Bilans"].get("MxWq1",0)
        Wp1_MO = self.state.data["Bilans"].get("MxWp1",0)
        Wq_MO = self.state.data["Bilans"].get("MxWq",0)
        Wp_MO = self.state.data["Bilans"].get("MxWp",0)
        
        W1_BLA = self.state.data["Bilans"].get("d1",0)
        W2_BLA = self.state.data["Bilans"].get("d2",0)
        W3_BLA = self.state.data["Bilans"].get("d3",0)
        W4_BLA = self.state.data["Bilans"].get("d4",0)
        W5_BLA = self.state.data["Bilans"].get("d5",0)
        W6_BLA = self.state.data["Bilans"].get("d6",0)
        W7_BLA = self.state.data["Bilans"].get("d7",0)
        W8_BLA = self.state.data["Bilans"].get("d8",0)
        Weau_BLA = self.state.data["Bilans"].get("dWeau",0)
        Pav_BLA = self.state.data["Bilans"].get("dpav",0)
        Pph_BLA = self.state.data["Bilans"].get("dpph",0)
        Wq1_BLA = self.state.data["Bilans"].get("dWq1",0)
        Wp1_BLA = self.state.data["Bilans"].get("dWp1",0)
        Wq_BLA = self.state.data["Bilans"].get("dWq",0)
        Wp_BLA = self.state.data["Bilans"].get("dWp",0)
        
        
        W1_MA = self.state.data["Bilans"].get("Md1",0)
        W2_MA = self.state.data["Bilans"].get("Md2",0)
        W3_MA = self.state.data["Bilans"].get("Md3",0)
        W4_MA = self.state.data["Bilans"].get("Md4",0)
        W5_MA = self.state.data["Bilans"].get("Md5",0)
        W6_MA = self.state.data["Bilans"].get("Md6",0)
        W7_MA = self.state.data["Bilans"].get("Md7",0)
        W8_MA = self.state.data["Bilans"].get("Md8",0)
        Weau_MA = self.state.data["Bilans"].get("MdWeau",0)
        Pav_MA = self.state.data["Bilans"].get("Mdpav",0)
        Pph_MA = self.state.data["Bilans"].get("Mdpph",0)
        Wq1_MA = self.state.data["Bilans"].get("MdWq1",0)
        Wp1_MA = self.state.data["Bilans"].get("MdWp1",0)
        Wq_MA = self.state.data["Bilans"].get("MdWq",0)
        Wp_MA = self.state.data["Bilans"].get("MdWp",0)

        # Forces à poussée horizontalz
        Pah_EV = 0
        Pw_EV = 0
        Pq2_EV = 0
        Pp2_EV = 0
        
        Pah_EH = self.state.data["Bilans"].get("Pah",0)
        Pw_EH = self.state.data["Bilans"].get("Peau",0)
        Pq2_EH = self.state.data["Bilans"].get("Pq2",0)
        Pp2_EH = self.state.data["Bilans"].get("Pp2",0)
        
        Pah_BLO = self.state.data["Bilans"].get("xpah",0)
        Pw_BLO = self.state.data["Bilans"].get("xpeau",0)
        Pq2_BLO = self.state.data["Bilans"].get("xPq2",0)
        Pp2_BLO = self.state.data["Bilans"].get("xPp2",0)
        
        Pah_MO = self.state.data["Bilans"].get("Mxpah",0)
        Pw_MO = self.state.data["Bilans"].get("Mxpeau",0)
        Pq2_MO = self.state.data["Bilans"].get("MPq2",0)
        Pp2_MO = self.state.data["Bilans"].get("MPp2",0)
        
        Pah_BLA = self.state.data["Bilans"].get("dpah",0)
        Pw_BLA = self.state.data["Bilans"].get("dpeau",0)
        Pq2_BLA = self.state.data["Bilans"].get("dPq2",0)
        Pp2_BLA = self.state.data["Bilans"].get("dPp2",0)
        
        Pah_MA = self.state.data["Bilans"].get("Mdpah",0)
        Pw_MA = self.state.data["Bilans"].get("Mdpeau",0)
        Pq2_MA = self.state.data["Bilans"].get("MdPq2",0)
        Pp2_MA = self.state.data["Bilans"].get("MdPp2",0)
        
        
        #  = self.state.data["Bilans"].get("Weau",0)
        self.ui.inputW1_EV.setText(str(W1_EV))
        self.ui.inputW2_EV.setText(str(W2_EV))
        self.ui.inputW3_EV.setText(str(W3_EV))
        self.ui.inputW4_EV.setText(str(W4_EV))
        self.ui.inputW5_EV.setText(str(W5_EV))
        self.ui.inputW6_EV.setText(str(W6_EV))
        self.ui.inputW7_EV.setText(str(W7_EV))
        self.ui.inputW8_EV.setText(str(W8_EV))
        self.ui.inputWeau_EV.setText(str(Weau_EV))
        self.ui.inputPav_EV.setText(str(Pav_EV))
        self.ui.inputPph_EV.setText(str(Pph_EV))
        self.ui.inputWp1_EV.setText(str(Wp1_EV))
        self.ui.inputWq1_EV.setText(str(Wq1_EV))
        self.ui.inputWq_EV.setText(str(Wq_EV))
        self.ui.inputWp_EV.setText(str(Wp_EV))
        self.ui.inputPah_EV.setText(str(Pah_EV))
        self.ui.inputPw_EV.setText(str(Pw_EV))
        self.ui.inputPq2_EV.setText(str(Pq2_EV))
        self.ui.inputPp2_EV.setText(str(Pp2_EV))
        
        self.ui.inputW1_EH.setText(str(W1_EH))
        self.ui.inputW2_EH.setText(str(W2_EH))
        self.ui.inputW3_EH.setText(str(W3_EH))
        self.ui.inputW4_EH.setText(str(W4_EH))
        self.ui.inputW5_EH.setText(str(W5_EH))
        self.ui.inputW6_EH.setText(str(W6_EH))
        self.ui.inputW7_EH.setText(str(W7_EH))
        self.ui.inputW8_EH.setText(str(W8_EH))
        self.ui.inputWeau_EH.setText(str(Weau_EH))
        self.ui.inputPav_EH.setText(str(Pav_EH))
        self.ui.inputPph_EH.setText(str(Pph_EH))
        self.ui.inputWp1_EH.setText(str(Wp1_EH))
        self.ui.inputWq1_EH.setText(str(Wq1_EH))
        self.ui.inputWq_EH.setText(str(Wq_EH))
        self.ui.inputWp_EH.setText(str(Wp_EH))
        self.ui.inputPah_EH.setText(str(Pah_EH))
        self.ui.inputPw_EH.setText(str(Pw_EH))
        self.ui.inputPq2_EH.setText(str(Pq2_EH))
        self.ui.inputPp2_EH.setText(str(Pp2_EH))
        
        self.ui.inputW1_BLO.setText(str(W1_BLO))
        self.ui.inputW2_BLO.setText(str(W2_BLO))
        self.ui.inputW3_BLO.setText(str(W3_BLO))
        self.ui.inputW4_BLO.setText(str(W4_BLO))
        self.ui.inputW5_BLO.setText(str(W5_BLO))
        self.ui.inputW6_BLO.setText(str(W6_BLO))
        self.ui.inputW7_BLO.setText(str(W7_BLO))
        self.ui.inputW8_BLO.setText(str(W8_BLO))
        self.ui.inputWeau_BLO.setText(str(Weau_BLO))
        self.ui.inputPav_BLO.setText(str(Pav_BLO))
        self.ui.inputPph_BLO.setText(str(Pph_BLO))
        self.ui.inputWp1_BLO.setText(str(Wp1_BLO))
        self.ui.inputWq1_BLO.setText(str(Wq1_BLO))
        self.ui.inputWq_BLO.setText(str(Wq_BLO))
        self.ui.inputWp_BLO.setText(str(Wp_BLO))
        self.ui.inputPah_BLO.setText(str(Pah_BLO))
        self.ui.inputPw_BLO.setText(str(Pw_BLO))
        self.ui.inputPq2_BLO.setText(str(Pq2_BLO))
        self.ui.inputPp2_BLO.setText(str(Pp2_BLO))
        
        self.ui.inputW1_MO.setText(str(W1_MO))
        self.ui.inputW2_MO.setText(str(W2_MO))
        self.ui.inputW3_MO.setText(str(W3_MO))
        self.ui.inputW4_MO.setText(str(W4_MO))
        self.ui.inputW5_MO.setText(str(W5_MO))
        self.ui.inputW6_MO.setText(str(W6_MO))
        self.ui.inputW7_MO.setText(str(W7_MO))
        self.ui.inputW8_MO.setText(str(W8_MO))
        self.ui.inputWeau_MO.setText(str(Weau_MO))
        self.ui.inputPav_MO.setText(str(Pav_MO))
        self.ui.inputPph_MO.setText(str(Pph_MO))
        self.ui.inputWp1_MO.setText(str(Wp1_MO))
        self.ui.inputWq1_MO.setText(str(Wq1_MO))
        self.ui.inputWq_MO.setText(str(Wq_MO))
        self.ui.inputWp_MO.setText(str(Wp_MO))
        self.ui.inputPah_MO.setText(str(Pah_MO))
        self.ui.inputPw_MO.setText(str(Pw_MO))
        self.ui.inputPq2_MO.setText(str(Pq2_MO))
        self.ui.inputPp2_MO.setText(str(Pp2_MO))
        
        self.ui.inputW1_BLA.setText(str(W1_BLA))
        self.ui.inputW2_BLA.setText(str(W2_BLA))
        self.ui.inputW3_BLA.setText(str(W3_BLA))
        self.ui.inputW4_BLA.setText(str(W4_BLA))
        self.ui.inputW5_BLA.setText(str(W5_BLA))
        self.ui.inputW6_BLA.setText(str(W6_BLA))
        self.ui.inputW7_BLA.setText(str(W7_BLA))
        self.ui.inputW8_BLA.setText(str(W8_BLA))
        self.ui.inputWeau_BLA.setText(str(Weau_BLA))
        self.ui.inputPav_BLA.setText(str(Pav_BLA))
        self.ui.inputPph_BLA.setText(str(Pph_BLA))
        self.ui.inputWp1_BLA.setText(str(Wp1_BLA))
        self.ui.inputWq1_BLA.setText(str(Wq1_BLA))
        self.ui.inputWq_BLA.setText(str(Wq_BLA))
        self.ui.inputWp_BLA.setText(str(Wp_BLA))
        self.ui.inputPah_BLA.setText(str(Pah_BLA))
        self.ui.inputPw_BLA.setText(str(Pw_BLA))
        self.ui.inputPq2_BLA.setText(str(Pq2_BLA))
        self.ui.inputPp2_BLA.setText(str(Pp2_BLA))
        
        self.ui.inputW1_MA.setText(str(W1_MA))
        self.ui.inputW2_MA.setText(str(W2_MA))
        self.ui.inputW3_MA.setText(str(W3_MA))
        self.ui.inputW4_MA.setText(str(W4_MA))
        self.ui.inputW5_MA.setText(str(W5_MA))
        self.ui.inputW6_MA.setText(str(W6_MA))
        self.ui.inputW7_MA.setText(str(W7_MA))
        self.ui.inputW8_MA.setText(str(W8_MA))
        self.ui.inputWeau_MA.setText(str(Weau_MA))
        self.ui.inputPav_MA.setText(str(Pav_MA))
        self.ui.inputPph_MA.setText(str(Pph_MA))
        self.ui.inputWp1_MA.setText(str(Wp1_MA))
        self.ui.inputWq1_MA.setText(str(Wq1_MA))
        self.ui.inputWq_MA.setText(str(Wq_MA))
        self.ui.inputWp_MA.setText(str(Wp_MA))
        self.ui.inputPah_MA.setText(str(Pah_MA))
        self.ui.inputPw_MA.setText(str(Pw_MA))
        self.ui.inputPq2_MA.setText(str(Pq2_MA))
        self.ui.inputPp2_MA.setText(str(Pp2_MA))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = BilansMurTContrefortDialog()
    dialog.show()
    sys.exit(app.exec())