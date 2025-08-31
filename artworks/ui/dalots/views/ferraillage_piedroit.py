from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import re
import math
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.generated.ferraillage_piedroit import Ui_Dialog
from artworks.ui.dalots.views.details_aciers_reels import DetailsAciersReelsDialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import dalot_default_state
from artworks.data.constants import *

def calc_acier_par_nomenclature(A):
    match = re.match(r"(\d*)HA(\d+)",A)
    n,d = match.group(1), match.group(2)
            
    real_sec = int(n) * math.pi * (int(d)/10)**2 / 4
    return round(real_sec, 2)

class FerraillagePiedroit(QDialog):
    def __init__(self, state=dalot_default_state):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
            
        self.state = state
            
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.connect_slots()
        QTimer.singleShot(300, self.start_check_inf_Amax)
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("icons/concrete.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Ferraillage piedroit")
    
    def init_from_state(self):
        A2tp = self.state.data["Ferraillage"]["Piedroit"].get("A2tp",0)
        A2ts = self.state.data["Ferraillage"]["Piedroit"].get("A2ts",0)
        A2t_min = self.state.data["Ferraillage"]["Piedroit"].get("A2t_min",0)
        if A2tp < A2t_min:
            self.ui.inputA2tp.setText(str(A2t_min))
        else:
            self.ui.inputA2tp.setText(str(A2tp))
            
        if self.state.data["Ferraillage"]["Piedroit"].get("A2rp",0):
            self.ui.inputA2rp.setText(str(self.state.data["Ferraillage"]["Piedroit"].get("A2rp",0)))
        if self.state.data["Ferraillage"]["Piedroit"].get("A2rs",0):
            self.ui.inputA2rs.setText(str(self.state.data["Ferraillage"]["Piedroit"].get("A2rs",0)))
        self.ui.inputA2ts.setText(str(A2ts))
        
        A1tp = self.state.data["Ferraillage"]["Piedroit"].get("A1tp",0)
        A1ts = self.state.data["Ferraillage"]["Piedroit"].get("A1ts",0)
        A1t_min = self.state.data["Ferraillage"]["Piedroit"].get("A1t_min",0)
        if A1tp < A1t_min:
            self.ui.inputA1tp.setText(str(A1t_min))
        else:
            self.ui.inputA1tp.setText(str(A1tp))
            
        if self.state.data["Ferraillage"]["Piedroit"].get("A1rp",0):
            self.ui.inputA1rp.setText(str(self.state.data["Ferraillage"]["Piedroit"].get("A1rp",0)))
        if self.state.data["Ferraillage"]["Piedroit"].get("A1rs",0):
            self.ui.inputA1rs.setText(str(self.state.data["Ferraillage"]["Piedroit"].get("A1rs",0)))
        self.ui.inputA1ts.setText(str(A1ts))
        
        
    def connect_slots(self):
        self.ui.boutonA2p.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA2s.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA1p.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA1s.clicked.connect(self.open_details_aciers_reels)

    
    def open_details_aciers_reels(self):
        button = self.sender()
        name = button.objectName()
        if name == "boutonA2p":
            title = "Aciers tendus en travée"
            Ast = float(self.ui.inputA2tp.text())
            Asr = self.ui.inputA2rp.text()
            
        elif name == "boutonA2s":
            title = "Aciers comprimés en travée"
            Ast = float(self.ui.inputA2ts.text())
            Asr = self.ui.inputA2rs.text()
            
        elif name == "boutonA1p":
            title = "Aciers tendus en appuis"
            Ast = float(self.ui.inputA1tp.text())
            Asr = self.ui.inputA1rp.text()
            
        elif name == "boutonA1s":
            title = "Aciers comprimés en appuis"
            Ast = float(self.ui.inputA1ts.text())
            Asr = self.ui.inputA1rs.text()
            
        
        e = 100 * self.state.data["Géométrie"].get("epaisseur_piedroit")    
        dialog = DetailsAciersReelsDialog(title=title, Ast=Ast, Asr=Asr, e=e)
        if dialog.exec():
            real_section = dialog.get_selected_steel()
            if real_section:
                if title == "Aciers tendus en travée":
                    self.ui.inputA2rp.setText(real_section)
                elif title == "Aciers comprimés en travée":
                    self.ui.inputA2rs.setText(real_section)
                elif title == "Aciers tendus en appuis":
                    self.ui.inputA1rp.setText(real_section)
                elif title == "Aciers comprimés en appuis":
                    self.ui.inputA1rs.setText(real_section)

            
    def results(self): 
        return {
            "A1rp":self.ui.inputA1rp.text(),
            "A1rs":self.ui.inputA1rs.text(),
            "A2rp":self.ui.inputA2rp.text(),
            "A2rs":self.ui.inputA2rs.text()
        }
    
    def start_check_inf_Amax(self):
        A2rp = self.state.data["Ferraillage"]["Piedroit"].get("A2rp")
        A2rs = self.state.data["Ferraillage"]["Piedroit"].get("A2rs")
        A1rp = self.state.data["Ferraillage"]["Piedroit"].get("A1rp")
        A1rs = self.state.data["Ferraillage"]["Piedroit"].get("A1rs")
        

        A2tp = self.state.data["Ferraillage"]["Piedroit"].get("A2tp")
        A2ts = self.state.data["Ferraillage"]["Piedroit"].get("A2ts")
        A1tp = self.state.data["Ferraillage"]["Piedroit"].get("A1tp")
        A1ts = self.state.data["Ferraillage"]["Piedroit"].get("A1ts")
        
        
        if not A2rp or not A2rs or not A1rp or not A1rs :
            Somme_aciers = max(A2tp + A2ts , A1tp + A1ts) 
        else:
            A2rp = calc_acier_par_nomenclature(A2rp)
            A2rs = calc_acier_par_nomenclature(A2rs)
            A2rp = calc_acier_par_nomenclature(A2rp)
            A2rs = calc_acier_par_nomenclature(A2rs)
             
            Somme_aciers = max(A2rp + A2rs , A1rp + A1rs)

        
        if Somme_aciers  > 0.04 * 10000 * self.state.data["Géométrie"].get("epaisseur_piedroit")  :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 2 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return

        
    def closeEvent(self,event):  
        A2rp = self.ui.inputA2rp.text()
        A2rs = self.ui.inputA2rs.text()
        A1rp = self.ui.inputA1rp.text()
        A1rs = self.ui.inputA1rs.text()
        

        A2ts = self.state.data["Ferraillage"]["Piedroit"].get("A2ts")
        A1ts = self.state.data["Ferraillage"]["Piedroit"].get("A1ts")
        
        if not A2rp or (not A2rs and A2ts != 0) or not A1rp or (not A1rs and A1ts != 0)  :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reélles d'aciers pour chaque élément ")
            event.ignore()
            return

        if A2rp:
            A2rp = calc_acier_par_nomenclature(A2rp)
        if A2rs:
            A2rs = calc_acier_par_nomenclature(A2rs)
        if A1rp:
            A1rp = calc_acier_par_nomenclature(A1rp)
        if A1rs:
            A1rs = calc_acier_par_nomenclature(A1rs)
        
        Somme_aciers = 0
        if A2rs and A1rs:
            Somme_aciers = max(A2rp + A2rs , A1rp + A1rs) 
        else:
            Somme_aciers = max(A2rp , A1rp)  
        
        if Somme_aciers  > 0.04 * 10000 * self.state.data["Géométrie"].get("epaisseur_radier") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 2 ! Vous pouvez resoudre le problème en augmentant l'epaisseur de la semelle ")
            self.accept()

        new_val = self.state.data["Ferraillage"]
        new_val["Piedroit"]["A1rp"] = self.ui.inputA1rp.text()
        new_val["Piedroit"]["A1rs"] = self.ui.inputA1rs.text()
        new_val["Piedroit"]["A2rp"] = self.ui.inputA2rp.text()
        new_val["Piedroit"]["A2rs"] = self.ui.inputA2rs.text()
        
        print(new_val)
        self.state.update("Ferraillage",new_val)
        event.accept()     
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = FerraillagePiedroit()
    dialog.show()
    sys.exit(app.exec())
