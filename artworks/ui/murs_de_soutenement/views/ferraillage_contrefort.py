from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.views.details_aciers_reels import DetailsAciersReelsDialog
from artworks.ui.murs_de_soutenement.generated.ferraillage_contrefort import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state
from artworks.data.constants import *
import re
import math

def calc_acier_par_nomenclature(A):
    match = re.match(r"(\d*)HA(\d+)",A)
    n,d = match.group(1), match.group(2)
            
    real_sec = int(n) * math.pi * (int(d)/10)**2 / 4
    return round(real_sec, 2)

class FerraillageContrefortDialog(QDialog):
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
        QTimer.singleShot(300, self.start_check_inf_Amax)
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons/concrete.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Ferraillage contrefort")
    
    def init_from_state(self):
        A7tp = self.state.data["Ferraillage"]["Contrefort"].get("A7tp")
        A7t_min = self.state.data["Ferraillage"]["Contrefort"].get("A7t_min")
        if A7tp < A7t_min:
            self.ui.inputA7tp.setText(str(A7t_min))
        else:
            self.ui.inputA7tp.setText(str(A7tp))
        if self.state.data["Ferraillage"]["Contrefort"].get("A7rp"):
            self.ui.inputA7rp.setText(str(self.state.data["Ferraillage"]["Contrefort"].get("A7rp")))
        
        A7ts = self.state.data["Ferraillage"]["Contrefort"].get("A7ts")
        
        if A7ts:
            self.ui.inputA7ts.setText(str(A7ts))
        if self.state.data["Ferraillage"]["Contrefort"].get("A7rs"):
            self.ui.inputA7rs.setText(str(self.state.data["Ferraillage"]["Contrefort"].get("A7rs")))
        
        
    def connect_slots(self):
        self.ui.boutonA7p.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA7s.clicked.connect(self.open_details_aciers_reels)
    
    def open_details_aciers_reels(self):
        button = self.sender()
        name = button.objectName()
        if name == "boutonA7p":
            title = "A7p"
            Ast = float(self.ui.inputA7tp.text())
            Asr = self.ui.inputA7rp.text()
            e = self.state.data["Ferraillage"]["Contrefort"].get("e7")
        elif name == "boutonA7s":
            title = "A7s"
            Ast = float(self.ui.inputA7ts.text())
            Asr = self.ui.inputA7rs.text()
            e = self.state.data["Ferraillage"]["Contrefort"].get("e7")
            
        dialog = DetailsAciersReelsDialog(title=title, Ast=Ast, Asr=Asr, e=e)
        if dialog.exec():
            real_section = dialog.get_selected_steel()
            if real_section:
                if title == "A7p":
                    self.ui.inputA7rp.setText(real_section)
                elif title == "A7s":
                    self.ui.inputA7rs.setText(real_section)
            
    def results(self): 
        return {
            "A7rp":self.ui.inputA7rp.text(),
            "A7rs":self.ui.inputA7rs.text()
        }
    
    def start_check_inf_Amax(self):
        A7rp = self.state.data["Ferraillage"]["Contrefort"].get("A7rp")
        A7rs = self.state.data["Ferraillage"]["Contrefort"].get("A7rs")
        A7tp = self.state.data["Ferraillage"]["Contrefort"].get("A7tp")
        A7ts = self.state.data["Ferraillage"]["Contrefort"].get("A7ts")
        
        Somme_aciers = 0
        if not A7rp or not A7rs:
            Somme_aciers = round(A7tp + A7ts, 2) 
        else:
            A7rp = calc_acier_par_nomenclature(A7rp)
            A7rs = calc_acier_par_nomenclature(A7rs)
            Somme_aciers = round(A7rp + A7rs, 2) 
        
        if Somme_aciers  > 0.04 * 100 * self.state.data["Ferraillage"]["Contrefort"].get("e7") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 2 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return

        
    def closeEvent(self,event):  
        A7rp = self.ui.inputA7rp.text()
        A7rs = self.ui.inputA7rs.text()
        A7tp = self.state.data["Ferraillage"]["Contrefort"].get("A7tp")
        A7ts = self.state.data["Ferraillage"]["Contrefort"].get("A7ts")
        
        if (not A7rp and A7tp != 0) or (not A7rs and A7ts) :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reélles d'aciers pour chaque élément ")
            event.ignore()
            return

        A7rp = calc_acier_par_nomenclature(A7rp)
        A7rs = calc_acier_par_nomenclature(A7rs)
        if A7rp:
            A7rp = calc_acier_par_nomenclature(A7rp)
        if A7rs:
            A7rs = calc_acier_par_nomenclature(A7rs)
        
        Somme_aciers = 0
        if A7rs and A7rp:
            Somme_aciers = A7rp + A7rs
        else:
            Somme_aciers = A7rp
        
        if Somme_aciers  > 0.04 * 100 * self.state.data["Ferraillage"]["Contrefort"].get("e7") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans cette section ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()

        
        self.state.update("Ferraillage",self.results(),"Contrefort")
        event.accept()      
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = FerraillageContrefortDialog()
    dialog.show()
    sys.exit(app.exec())
