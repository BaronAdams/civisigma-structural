from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.views.details_aciers_reels import DetailsAciersReelsDialog
from artworks.ui.murs_de_soutenement.generated.ferraillage_semelles_mur_T_P import Ui_Dialog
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

class FerraillageSemelleMur_T_P_Dialog(QDialog):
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
        self.setWindowTitle("Ferraillage semelle")
    
    def init_from_state(self):
        A2t = self.state.data["Ferraillage"]["Semelle"].get("A2t")
        A2t_min = self.state.data["Ferraillage"]["Semelle"].get("A2t_min")
        if A2t < A2t_min:
            self.ui.inputA2t.setText(str(A2t_min))
        else:
            self.ui.inputA2t.setText(str(A2t))
        if self.state.data["Ferraillage"]["Semelle"].get("A2r"):
            self.ui.inputA2r.setText(str(self.state.data["Ferraillage"]["Semelle"].get("A2r")))
        
        A3t = self.state.data["Ferraillage"]["Semelle"].get("A3t")
        A3t_min = self.state.data["Ferraillage"]["Semelle"].get("A3t_min")
        if A3t < A3t_min:
            self.ui.inputA3t.setText(str(A3t_min))
        else:
            self.ui.inputA3t.setText(str(A3t))
        if self.state.data["Ferraillage"]["Semelle"].get("A3r"):
            self.ui.inputA3r.setText(str(self.state.data["Ferraillage"]["Semelle"].get("A3r")))
        
        
    def connect_slots(self):
        self.ui.boutonA2.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA3.clicked.connect(self.open_details_aciers_reels)
    
    def open_details_aciers_reels(self):
        button = self.sender()
        name = button.objectName()
        if name == "boutonA2":
            title = "A2"
            Ast = float(self.ui.inputA2t.text())
            Asr = self.ui.inputA2r.text()
            e = self.state.data["Ferraillage"]["Semelle"].get("e2")
        elif name == "boutonA3":
            title = "A3"
            Ast = float(self.ui.inputA3t.text())
            Asr = self.ui.inputA3r.text()
            e = self.state.data["Ferraillage"]["Semelle"].get("e3")
            
        dialog = DetailsAciersReelsDialog(title=title, Ast=Ast, Asr=Asr, e=e)
        if dialog.exec():
            real_section = dialog.get_selected_steel()
            if real_section:
                if title == "A2":
                    self.ui.inputA2r.setText(real_section)
                elif title == "A3":
                    self.ui.inputA3r.setText(real_section)
            
    def results(self): 
        return {
            "A2r":self.ui.inputA2r.text(),
            "A3r":self.ui.inputA2r.text()
        }
    
    def start_check_inf_Amax(self):
        A2r = self.state.data["Ferraillage"]["Semelle"].get("A2r")
        A2t = self.state.data["Ferraillage"]["Semelle"].get("A2t")
        A3r = self.state.data["Ferraillage"]["Semelle"].get("A3r")
        A3t = self.state.data["Ferraillage"]["Semelle"].get("A3t")
        
        if not A2r or not A3r:
            Somme_aciers_2 = round(A2t, 2) 
            Somme_aciers_3 = round(A3t, 2) 
        else:
            A2r = calc_acier_par_nomenclature(A2r)
            A3r = calc_acier_par_nomenclature(A3r)
            Somme_aciers_2 = round(A2r, 2) 
            Somme_aciers_3 = round(A3r, 2) 

        print("Somme des aciers dans la section 2 : ",Somme_aciers_2," cm²")
        print("Somme des aciers dans la section 3 : ",Somme_aciers_3," cm²")
        print("Epaisseur dans la section 2 ",self.state.data["Ferraillage"]["Semelle"].get("e2")," cm")
        
        if Somme_aciers_2  > 0.04 * 100 * self.state.data["Ferraillage"]["Semelle"].get("e2") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 2 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return
        if Somme_aciers_3  > 0.04 * 100 * self.state.data["Ferraillage"]["Semelle"].get("e3") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 3 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return
        
    def closeEvent(self,event):  
        A2r = self.ui.inputA2r.text()
        A3r = self.ui.inputA3r.text()
        
        if not A2r or not A3r :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reélles d'aciers pour chaque élément ")
            event.ignore()
            return

        A2r = calc_acier_par_nomenclature(A2r)
        A3r = calc_acier_par_nomenclature(A3r)
        
        Somme_aciers_2 = round(A2r, 2) 
        Somme_aciers_3 = round(A3r, 2) 

        print("Somme des aciers dans la section 2 : ",Somme_aciers_2," cm²")
        print("Somme des aciers dans la section 3 : ",Somme_aciers_3," cm²")
        print("Epaisseur dans la section 2 ",self.state.data["Ferraillage"]["Semelle"].get("e2")," cm")
        
        if Somme_aciers_2  > 0.04 * 100 * self.state.data["Ferraillage"]["Semelle"].get("e2") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 2 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_3  > 0.04 * 100 * self.state.data["Ferraillage"]["Semelle"].get("e3") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 2 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        
        self.state.update("Ferraillage",self.results(),"Semelle")
        event.accept()      
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = FerraillageSemelleMur_T_P_Dialog()
    dialog.show()
    sys.exit(app.exec())
