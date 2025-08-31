from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import re
import math
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.ferraillage_voile_as_mur_L import Ui_Dialog
from artworks.ui.murs_de_soutenement.views.details_aciers_reels import DetailsAciersReelsDialog

def calc_acier_par_nomenclature(A):
    match = re.match(r"(\d*)HA(\d+)",A)
    n,d = match.group(1), match.group(2)
            
    real_sec = int(n) * math.pi * (int(d)/10)**2 / 4
    return round(real_sec, 2)


class AciersSecondairesVoileMur_L(QDialog):
    def __init__(self, state, callback, is_new_project, manager):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        
        self.state = state
        self.callback = callback
        self.is_new_project = is_new_project
        self.manager = manager
        
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.connect_slots()
        QTimer.singleShot(300, self.start_check_inf_Amax)
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/icon-géométrie-dalot.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Ferraillage voile - Aciers secondaires")
    
    def init_from_state(self):     
        A5ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A5ts_hfar")
        self.ui.inputA5t_hfar.setText(str(A5ts_hfar))
        A5ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A5ts_vfav")
        self.ui.inputA5t_vfav.setText(str(A5ts_vfav))
        A5ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A5ts_hfav")
        self.ui.inputA5t_hfav.setText(str(A5ts_hfav))
        if self.state.data["Ferraillage"]["Voile"].get("A5rs_hfar"):
            self.ui.inputA5r_hfar.setText(str(self.state.data["Ferraillage"]["Voile"].get("A5rs_hfar")))
        if self.state.data["Ferraillage"]["Voile"].get("A5rs_vfav"):
            self.ui.inputA5r_vfav.setText(str(self.state.data["Ferraillage"]["Voile"].get("A5rs_vfav")))
        if self.state.data["Ferraillage"]["Voile"].get("A5rs_hfav"):
            self.ui.inputA5r_hfav.setText(str(self.state.data["Ferraillage"]["Voile"].get("A5rs_hfav")))
        
             
        A4ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A4ts_hfar")
        self.ui.inputA4t_hfar.setText(str(A4ts_hfar))
        A4ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A4ts_vfav")
        self.ui.inputA4t_vfav.setText(str(A4ts_vfav))
        A4ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A4ts_hfav")
        self.ui.inputA4t_hfav.setText(str(A4ts_hfav))
        if self.state.data["Ferraillage"]["Voile"].get("A4rs_hfar"):
            self.ui.inputA4r_hfar.setText(str(self.state.data["Ferraillage"]["Voile"].get("A4rs_hfar")))
        if self.state.data["Ferraillage"]["Voile"].get("A4rs_vfav"):
            self.ui.inputA4r_vfav.setText(str(self.state.data["Ferraillage"]["Voile"].get("A4rs_vfav")))
        if self.state.data["Ferraillage"]["Voile"].get("A4rs_hfav"):
            self.ui.inputA4r_hfav.setText(str(self.state.data["Ferraillage"]["Voile"].get("A4rs_hfav")))
        
        
        A3ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A3ts_hfar")
        self.ui.inputA3t_hfar.setText(str(A3ts_hfar))
        A3ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A3ts_vfav")
        self.ui.inputA3t_vfav.setText(str(A3ts_vfav))
        A3ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A3ts_hfav")
        self.ui.inputA3t_hfav.setText(str(A3ts_hfav))
        if self.state.data["Ferraillage"]["Voile"].get("A3rs_hfar"):
            self.ui.inputA3r_hfar.setText(str(self.state.data["Ferraillage"]["Voile"].get("A3rs_hfar")))
        if self.state.data["Ferraillage"]["Voile"].get("A3rs_vfav"):
            self.ui.inputA3r_vfav.setText(str(self.state.data["Ferraillage"]["Voile"].get("A3rs_vfav")))
        if self.state.data["Ferraillage"]["Voile"].get("A3rs_hfav"):
            self.ui.inputA3r_hfav.setText(str(self.state.data["Ferraillage"]["Voile"].get("A3rs_hfav")))
        
             
        A1ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A1ts_hfar")
        self.ui.inputA1t_hfar.setText(str(A1ts_hfar))
        A1ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A1ts_vfav")
        self.ui.inputA1t_vfav.setText(str(A1ts_vfav))
        A1ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A1ts_hfav")
        self.ui.inputA1t_hfav.setText(str(A1ts_hfav))
        if self.state.data["Ferraillage"]["Voile"].get("A1rs_hfar"):
            self.ui.inputA1r_hfar.setText(str(self.state.data["Ferraillage"]["Voile"].get("A1rs_hfar")))
        if self.state.data["Ferraillage"]["Voile"].get("A1rs_vfav"):
            self.ui.inputA1r_vfav.setText(str(self.state.data["Ferraillage"]["Voile"].get("A1rs_vfav")))
        if self.state.data["Ferraillage"]["Voile"].get("A1rs_hfav"):
            self.ui.inputA1r_hfav.setText(str(self.state.data["Ferraillage"]["Voile"].get("A1rs_hfav")))
           
        
    def connect_slots(self):
        self.ui.radioButtonAs.toggled.connect(self.on_radio_selected)
        self.ui.radioButtonAp.toggled.connect(self.on_radio_selected)
        self.ui.boutonA1_hfar.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA1_vfav.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA1_hfav.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA4_hfar.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA4_vfav.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA4_hfav.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA3_hfar.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA3_vfav.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA3_hfav.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA5_hfar.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA5_vfav.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA5_hfav.clicked.connect(self.open_details_aciers_reels)

    def start_check_inf_Amax(self):
        A5rp = self.state.data["Ferraillage"]["Voile"].get("A5rp")
        A4rp = self.state.data["Ferraillage"]["Voile"].get("A4rp")
        A3rp = self.state.data["Ferraillage"]["Voile"].get("A3rp")
        A1rp = self.state.data["Ferraillage"]["Voile"].get("A1rp")
        A5rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A5rs_hfar")
        A5rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A5rs_vfav")
        A5rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A5rs_hfav")     
        A4rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A4rs_hfar")
        A4rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A4rs_vfav")
        A4rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A4rs_hfav")  
        A3rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A3rs_hfar")
        A3rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A3rs_vfav")
        A3rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A3rs_hfav")
        A1rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A1rs_hfar")
        A1rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A1rs_vfav")
        A1rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A1rs_hfav")
        
        
        A5tp = self.state.data["Ferraillage"]["Voile"].get("A5tp")
        A4tp = self.state.data["Ferraillage"]["Voile"].get("A4tp")
        A3tp = self.state.data["Ferraillage"]["Voile"].get("A3tp")
        A1tp = self.state.data["Ferraillage"]["Voile"].get("A1tp")
        A5ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A5ts_hfar")
        A5ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A5ts_vfav")
        A5ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A5ts_hfav")     
        A4ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A4ts_hfar")
        A4ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A4ts_vfav")
        A4ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A4ts_hfav")  
        A3ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A3ts_hfar")
        A3ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A3ts_vfav")
        A3ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A3ts_hfav")
        A1ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A1ts_hfar")
        A1ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A1ts_vfav")
        A1ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A1ts_hfav")
        
        if not A3rp or not A1rp or not A5rp or not A4rp or not A3rs_hfar or not A3rs_vfav or not A3rs_hfav or not A5rs_hfar or not A5rs_vfav or not A5rs_hfav or not A4rs_hfar or not A4rs_vfav or not A4rs_hfav or not A1rs_hfar or not A1rs_vfav or not A1rs_hfav :
            Somme_aciers_1 = round(A1tp + A1ts_hfar + A1ts_vfav + A1ts_hfav, 2) 
            Somme_aciers_4 = round(A4tp + A4ts_hfar + A4ts_vfav + A4ts_hfav, 2)
            Somme_aciers_5 = round(A5tp + A5ts_hfar + A5ts_vfav + A5ts_hfav, 2) 
            Somme_aciers_3 = round(A3tp + A3ts_hfar + A3ts_vfav + A3ts_hfav, 2)
        else:
            A5rp = calc_acier_par_nomenclature(A5rp)
            A4rp = calc_acier_par_nomenclature(A4rp)
            A3rp = calc_acier_par_nomenclature(A3rp)
            A1rp = calc_acier_par_nomenclature(A1rp)
            
            A5rs_hfar = calc_acier_par_nomenclature(A5rs_hfar)
            A5rs_vfav = calc_acier_par_nomenclature(A5rs_vfav)
            A5rs_hfav = calc_acier_par_nomenclature(A5rs_hfav)     
            A4rs_hfar = calc_acier_par_nomenclature(A4rs_hfar)
            A4rs_vfav = calc_acier_par_nomenclature(A4rs_vfav)
            A4rs_hfav = calc_acier_par_nomenclature(A4rs_hfav)  
            A3rs_hfar = calc_acier_par_nomenclature(A3rs_hfar)
            A3rs_vfav = calc_acier_par_nomenclature(A3rs_vfav)
            A3rs_hfav = calc_acier_par_nomenclature(A3rs_hfav)
            A1rs_hfar = calc_acier_par_nomenclature(A1rs_hfar)
            A1rs_vfav = calc_acier_par_nomenclature(A1rs_vfav)
            A1rs_hfav = calc_acier_par_nomenclature(A1rs_hfav)
            
            Somme_aciers_1 = round(A1rp + A1rs_hfar + A1rs_vfav + A1rs_hfav, 2) 
            Somme_aciers_3 = round(A3rp + A3rs_hfar + A3rs_vfav + A3rs_hfav,2)  
            Somme_aciers_4 = round(A4rp + A4rs_hfar + A4rs_vfav + A4rs_hfav,2) 
            Somme_aciers_5 = round(A5rp + A5rs_hfar + A5rs_vfav + A5rs_hfav,2) 

        print("Somme des aciers dans la section 1 : ",Somme_aciers_1," cm²")
        print("Somme des aciers dans la section 3 : ",Somme_aciers_3," cm²")
        print("Somme des aciers dans la section 4 : ",Somme_aciers_4," cm²")
        print("Somme des aciers dans la section 5 : ",Somme_aciers_5," cm²")
        print("Epaisseur dans la section 1 ",self.state.data["Ferraillage"]["Voile"].get("e1")," cm")
        
        if Somme_aciers_1  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e1") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 1 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return
        if Somme_aciers_3  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e3") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 3 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return
        if Somme_aciers_4  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e4") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 4 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return
        if Somme_aciers_5  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e5") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 5 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return
    
    def open_details_aciers_reels(self):
        button = self.sender()
        name = button.objectName()
        print(name)
        if name == "boutonA1_hfar":
            title = "A1 horizontale face arrière"
            Ast = float(self.ui.inputA1t_hfar.text())
            Asr = self.ui.inputA1r_hfar.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e1")
        elif name == "boutonA1_hfav":
            title = "A1 horizontale face avant"
            Ast = float(self.ui.inputA1t_hfav.text())
            Asr = self.ui.inputA1r_hfav.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e1")
        elif name == "boutonA1_vfav":
            title = "A1 verticale face avant"
            Ast = float(self.ui.inputA1t_vfav.text())
            Asr = self.ui.inputA1r_vfav.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e1")
            
        if name == "boutonA4_hfar":
            title = "A4 horizontale face arrière"
            Ast = float(self.ui.inputA4t_hfar.text())
            Asr = self.ui.inputA4r_hfar.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e4")
        elif name == "boutonA4_hfav":
            title = "A4 horizontale face avant"
            Ast = float(self.ui.inputA4t_hfav.text())
            Asr = self.ui.inputA4r_hfav.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e4")
        elif name == "boutonA4_vfav":
            title = "A4 verticale face avant"
            Ast = float(self.ui.inputA4t_vfav.text())
            Asr = self.ui.inputA4r_vfav.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e4")
            
        if name == "boutonA5_hfar":
            title = "A5 horizontale face arrière"
            Ast = float(self.ui.inputA5t_hfar.text())
            Asr = self.ui.inputA5r_hfar.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e5")
        elif name == "boutonA5_hfav":
            title = "A5 horizontale face avant"
            Ast = float(self.ui.inputA5t_hfav.text())
            Asr = self.ui.inputA5r_hfav.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e5")
        elif name == "boutonA5_vfav":
            title = "A5 verticale face avant"
            Ast = float(self.ui.inputA5t_vfav.text())
            Asr = self.ui.inputA5r_vfav.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e5")
            
        if name == "boutonA3_hfar":
            title = "A3 horizontale face arrière"
            Ast = float(self.ui.inputA3t_hfar.text())
            Asr = self.ui.inputA3r_hfar.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e3")
        elif name == "boutonA3_hfav":
            title = "A3 horizontale face avant"
            Ast = float(self.ui.inputA3t_hfav.text())
            Asr = self.ui.inputA3r_hfav.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e3")
        elif name == "boutonA3_vfav":
            title = "A3 verticale face avant"
            Ast = float(self.ui.inputA3t_vfav.text())
            Asr = self.ui.inputA3r_vfav.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e3")
        
        # print(title)
        dialog = DetailsAciersReelsDialog(title=title, Ast=Ast, Asr=Asr, e=e)
        if dialog.exec():
            real_section = dialog.get_selected_steel()
            if real_section:
                if title == "A1 horizontale face arrière":
                    self.ui.inputA1r_hfar.setText(real_section)
                elif title == "A1 horizontale face avant":               
                    self.ui.inputA1r_hfav.setText(real_section)
                elif title == "A1 verticale face avant":               
                    self.ui.inputA1r_vfav.setText(real_section)
                elif title == "A4 horizontale face arrière":
                    self.ui.inputA4r_hfar.setText(real_section)
                elif title == "A4 horizontale face avant":               
                    self.ui.inputA4r_hfav.setText(real_section)
                elif title == "A4 verticale face avant":               
                    self.ui.inputA4r_vfav.setText(real_section)
                elif title == "A5 horizontale face arrière":
                    self.ui.inputA5r_hfar.setText(real_section)
                elif title == "A5 horizontale face avant":               
                    self.ui.inputA5r_hfav.setText(real_section)
                elif title == "A5 verticale face avant":               
                    self.ui.inputA5r_vfav.setText(real_section)
                elif title == "A3 horizontale face arrière":
                    self.ui.inputA3r_hfar.setText(real_section)
                elif title == "A3 horizontale face avant":               
                    self.ui.inputA3r_hfav.setText(real_section)
                elif title == "A3 verticale face avant":               
                    self.ui.inputA3r_vfav.setText(real_section)
                                        
    def results(self): 
        return {
            "A5ts_hfar":float(self.ui.inputA5t_hfar.text()) ,
            "A5rs_hfar":self.ui.inputA5r_hfar.text() ,
            "A5ts_vfav":float(self.ui.inputA5t_vfav.text()) ,
            "A5rs_vfav":self.ui.inputA5r_vfav.text() ,
            "A5ts_hfav":float(self.ui.inputA5t_hfav.text()) ,
            "A5rs_hfav":self.ui.inputA5r_hfav.text() ,
            "A4ts_hfar":float(self.ui.inputA4t_hfar.text()) ,
            "A4rs_hfar":self.ui.inputA4r_hfar.text() ,
            "A4ts_vfav":float(self.ui.inputA4t_vfav.text()) ,
            "A4rs_vfav":self.ui.inputA4r_vfav.text() ,
            "A4ts_hfav":float(self.ui.inputA4t_hfav.text()) ,
            "A4rs_hfav":self.ui.inputA4r_hfav.text() ,
            "A3ts_hfar":float(self.ui.inputA3t_hfar.text()) ,
            "A3rs_hfar":self.ui.inputA3r_hfar.text() ,
            "A3ts_vfav":float(self.ui.inputA3t_vfav.text()) ,
            "A3rs_vfav":self.ui.inputA3r_vfav.text() ,
            "A3ts_hfav":float(self.ui.inputA3t_hfav.text()) ,
            "A3rs_hfav":self.ui.inputA3r_hfav.text() ,
            "A1ts_hfar":float(self.ui.inputA1t_hfar.text()) ,
            "A1rs_hfar":self.ui.inputA1r_hfar.text(),
            "A1ts_vfav":float(self.ui.inputA1t_vfav.text()) ,
            "A1rs_vfav":self.ui.inputA1r_vfav.text(),
            "A1ts_hfav":float(self.ui.inputA1t_hfav.text()) ,
            "A1rs_hfav":self.ui.inputA1r_hfav.text() 
        }

    
    def closeEvent(self,event):   
        A5rs_hfar = self.ui.inputA5r_hfar.text()
        A5rs_vfav = self.ui.inputA5r_vfav.text()
        A5rs_hfav = self.ui.inputA5r_hfav.text()     
        A4rs_hfar = self.ui.inputA4r_hfar.text()
        A4rs_vfav = self.ui.inputA4r_vfav.text()
        A4rs_hfav = self.ui.inputA4r_hfav.text()  
        A3rs_hfar = self.ui.inputA3r_hfar.text()
        A3rs_vfav = self.ui.inputA3r_vfav.text()
        A3rs_hfav = self.ui.inputA3r_hfav.text()
        A1rs_hfar = self.ui.inputA1r_hfar.text()
        A1rs_vfav = self.ui.inputA1r_vfav.text()
        A1rs_hfav = self.ui.inputA1r_hfav.text()
        
        if (not A3rs_hfar and float(self.ui.inputA3t_hfar.text()) != 0 ) or (not A3rs_vfav and float(self.ui.inputA3t_vfav.text()) != 0 ) or (not A3rs_hfav and float(self.ui.inputA3t_hfav.text()) != 0 ) or (not A5rs_hfar and float(self.ui.inputA5t_hfar.text()) != 0 ) or (not A5rs_vfav and float(self.ui.inputA5t_vfav.text()) != 0 ) or (not A5rs_hfav and float(self.ui.inputA5t_hfav.text()) != 0 ) or (not A4rs_hfar and float(self.ui.inputA4t_hfar.text()) != 0 ) or (not A4rs_vfav and float(self.ui.inputA4t_vfav.text()) != 0 ) or (not A4rs_hfav and float(self.ui.inputA4t_hfav.text()) != 0 ) or (not A1rs_hfar and float(self.ui.inputA1t_hfar.text()) != 0 ) or (not A1rs_vfav and float(self.ui.inputA1t_vfav.text()) != 0 ) or (not A1rs_hfav and float(self.ui.inputA1t_hfav.text()) != 0 ) :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reéls des aciers secondaires dans chaque niveau de ferraillage ")
            event.ignore()
            return
        
        A5rp = self.state.data["Ferraillage"]["Voile"].get("A5rp")
        A4rp = self.state.data["Ferraillage"]["Voile"].get("A4rp")
        A3rp = self.state.data["Ferraillage"]["Voile"].get("A3rp")
        A1rp = self.state.data["Ferraillage"]["Voile"].get("A1rp")
        
        if not A3rp or not A1rp or not A5rp or not A4rp :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reéls des aciers principaux dans chaque niveau de ferraillage ")
            event.ignore()
            return

        A5rp = calc_acier_par_nomenclature(A5rp)
        A4rp = calc_acier_par_nomenclature(A4rp)
        A3rp = calc_acier_par_nomenclature(A3rp)
        A1rp = calc_acier_par_nomenclature(A1rp)
        
        A5rs_hfar = calc_acier_par_nomenclature(A5rs_hfar)
        A5rs_vfav = calc_acier_par_nomenclature(A5rs_vfav)
        A5rs_hfav = calc_acier_par_nomenclature(A5rs_hfav)     
        A4rs_hfar = calc_acier_par_nomenclature(A4rs_hfar)
        A4rs_vfav = calc_acier_par_nomenclature(A4rs_vfav)
        A4rs_hfav = calc_acier_par_nomenclature(A4rs_hfav)  
        A3rs_hfar = calc_acier_par_nomenclature(A3rs_hfar)
        A3rs_vfav = calc_acier_par_nomenclature(A3rs_vfav)
        A3rs_hfav = calc_acier_par_nomenclature(A3rs_hfav)
        A1rs_hfar = calc_acier_par_nomenclature(A1rs_hfar)
        A1rs_vfav = calc_acier_par_nomenclature(A1rs_vfav)
        A1rs_hfav = calc_acier_par_nomenclature(A1rs_hfav)
        
        Somme_aciers_1 = round(A1rp + A1rs_hfar + A1rs_vfav + A1rs_hfav,2) 
        Somme_aciers_3 = round(A3rp + A3rs_hfar + A3rs_vfav + A3rs_hfav, 2) 
        Somme_aciers_4 = round(A4rp + A4rs_hfar + A4rs_vfav + A4rs_hfav, 2) 
        Somme_aciers_5 = round(A5rp + A5rs_hfar + A5rs_vfav + A5rs_hfav, 2) 

        if Somme_aciers_1  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e1") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 1 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_3  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e3") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 3 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_4  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e4") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 4 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_5  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e5") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 5 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
 
        self.state.update("Ferraillage",self.results(),"Voile") 
        event.accept()

    def on_radio_selected(self):
        self.state.update("Ferraillage",self.results(),"Voile") 
        radio = self.sender()
        if radio.isChecked():
            self.accept()
            self.callback(radio.text())
    
        

    
