from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, QTimer
import re
import math
import sys
# from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.ferraillage_voile_ap_murT_contrefort import Ui_Dialog
from artworks.ui.murs_de_soutenement.views.details_aciers_reels import DetailsAciersReelsDialog

def calc_acier_par_nomenclature(A):
    match = re.match(r"(\d*)HA(\d+)",A)
    n,d = match.group(1), match.group(2)
            
    real_sec = int(n) * math.pi * (int(d)/10)**2 / 4
    return round(real_sec, 2)

class AciersPrincipauxVoileMurT_Contrefort(QDialog):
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
        self.setWindowTitle("Ferraillage voile - Aciers principaux")
    
    def init_from_state(self):
        A6tp_travee = self.state.data["Ferraillage"]["Voile"].get("A6tp_travee")
        A6tp_appuis = self.state.data["Ferraillage"]["Voile"].get("A6tp_appuis")
        A6t_min_travee = self.state.data["Ferraillage"]["Voile"].get("A6t_min_travee")
        A6t_min_appuis = self.state.data["Ferraillage"]["Voile"].get("A6t_min_appuis")
        if A6tp_travee < A6t_min_travee:
            self.ui.inputA6t_travee.setText(str(A6t_min_travee))
        else:
            self.ui.inputA6t_travee.setText(str(A6tp_travee))
            
        if A6tp_appuis < A6t_min_appuis:
            self.ui.inputA6t_appuis.setText(str(A6t_min_appuis))
        else:
            self.ui.inputA6t_appuis.setText(str(A6tp_appuis))
        if self.state.data["Ferraillage"]["Voile"].get("A6rp_travee"):
            self.ui.inputA6r_travee.setText(str(self.state.data["Ferraillage"]["Voile"].get("A6rp_travee")))
        if self.state.data["Ferraillage"]["Voile"].get("A6rp_appuis"):
            self.ui.inputA6r_appuis.setText(str(self.state.data["Ferraillage"]["Voile"].get("A6rp_appuis")))
        
        
       
        A5tp_travee = self.state.data["Ferraillage"]["Voile"].get("A5tp_travee")
        A5tp_appuis = self.state.data["Ferraillage"]["Voile"].get("A5tp_appuis")
        A5t_min_travee = self.state.data["Ferraillage"]["Voile"].get("A5t_min_travee")
        A5t_min_appuis = self.state.data["Ferraillage"]["Voile"].get("A5t_min_appuis")
        if A5tp_travee < A5t_min_travee:
            self.ui.inputA5t_travee.setText(str(A5t_min_travee))
        else:
            self.ui.inputA5t_travee.setText(str(A5tp_travee))
            
        if A5tp_appuis < A5t_min_appuis:
            self.ui.inputA5t_appuis.setText(str(A5t_min_appuis))
        else:
            self.ui.inputA5t_appuis.setText(str(A5tp_appuis))
        if self.state.data["Ferraillage"]["Voile"].get("A5rp_travee"):
            self.ui.inputA5r_travee.setText(str(self.state.data["Ferraillage"]["Voile"].get("A5rp_travee")))
        if self.state.data["Ferraillage"]["Voile"].get("A5rp_appuis"):
            self.ui.inputA5r_appuis.setText(str(self.state.data["Ferraillage"]["Voile"].get("A5rp_appuis")))
        
        
       
        A4tp_travee = self.state.data["Ferraillage"]["Voile"].get("A4tp_travee")
        A4tp_appuis = self.state.data["Ferraillage"]["Voile"].get("A4tp_appuis")
        A4t_min_travee = self.state.data["Ferraillage"]["Voile"].get("A4t_min_travee")
        A4t_min_appuis = self.state.data["Ferraillage"]["Voile"].get("A4t_min_appuis")
        if A4tp_travee < A4t_min_travee:
            self.ui.inputA4t_travee.setText(str(A4t_min_travee))
        else:
            self.ui.inputA4t_travee.setText(str(A4tp_travee))
            
        if A4tp_appuis < A4t_min_appuis:
            self.ui.inputA4t_appuis.setText(str(A4t_min_appuis))
        else:
            self.ui.inputA4t_appuis.setText(str(A4tp_appuis))
        if self.state.data["Ferraillage"]["Voile"].get("A4rp_travee"):
            self.ui.inputA4r_travee.setText(str(self.state.data["Ferraillage"]["Voile"].get("A4rp_travee")))
        if self.state.data["Ferraillage"]["Voile"].get("A4rp_appuis"):
            self.ui.inputA4r_appuis.setText(str(self.state.data["Ferraillage"]["Voile"].get("A4rp_appuis")))
        
        
       
        A1tp_travee = self.state.data["Ferraillage"]["Voile"].get("A1tp_travee")
        A1tp_appuis = self.state.data["Ferraillage"]["Voile"].get("A1tp_appuis")
        A1t_min_travee = self.state.data["Ferraillage"]["Voile"].get("A1t_min_travee")
        A1t_min_appuis = self.state.data["Ferraillage"]["Voile"].get("A1t_min_appuis")
        if A1tp_travee < A1t_min_travee:
            self.ui.inputA1t_travee.setText(str(A1t_min_travee))
        else:
            self.ui.inputA1t_travee.setText(str(A1tp_travee))
            
        if A1tp_appuis < A1t_min_appuis:
            self.ui.inputA1t_appuis.setText(str(A1t_min_appuis))
        else:
            self.ui.inputA1t_appuis.setText(str(A1tp_appuis))
        if self.state.data["Ferraillage"]["Voile"].get("A1rp_travee"):
            self.ui.inputA1r_travee.setText(str(self.state.data["Ferraillage"]["Voile"].get("A1rp_travee")))
        if self.state.data["Ferraillage"]["Voile"].get("A1rp_appuis"):
            self.ui.inputA1r_appuis.setText(str(self.state.data["Ferraillage"]["Voile"].get("A1rp_appuis")))
        
        
    def connect_slots(self):
        self.ui.radioButtonAs.toggled.connect(self.on_radio_selected)
        self.ui.radioButtonAp.toggled.connect(self.on_radio_selected)
        self.ui.boutonA1_appuis.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA1_travee.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA4_appuis.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA4_travee.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA5_appuis.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA5_travee.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA6_appuis.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA6_travee.clicked.connect(self.open_details_aciers_reels)
    
    def open_details_aciers_reels(self):
        button = self.sender()
        name = button.objectName()
        if name == "boutonA1_appuis":
            title = "A1 (en appuis)"
            Ast = float(self.ui.inputA1t_appuis.text())
            Asr = self.ui.inputA1r_appuis.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e1")
        elif name == "boutonA1_travee":
            title = "A1 (en travee)"
            Ast = float(self.ui.inputA1t_travee.text())
            Asr = self.ui.inputA1r_travee.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e1")
        elif name == "boutonA4_appuis":
            title = "A4 (en appuis)"
            Ast = float(self.ui.inputA4t_appuis.text())
            Asr = self.ui.inputA4r_appuis.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e4")
        elif name == "boutonA4_travee":
            title = "A4 (en travee)"
            Ast = float(self.ui.inputA4t_travee.text())
            Asr = self.ui.inputA4r_travee.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e4")
        elif name == "boutonA5_appuis":
            title = "A5 (en appuis)"
            Ast = float(self.ui.inputA5t_appuis.text())
            Asr = self.ui.inputA5r_appuis.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e5")
        elif name == "boutonA5_travee":
            title = "A5 (en travee)"
            Ast = float(self.ui.inputA5t_travee.text())
            Asr = self.ui.inputA5r_travee.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e5")
        elif name == "boutonA6_appuis":
            title = "A6 (en appuis)"
            Ast = float(self.ui.inputA6t_appuis.text())
            Asr = self.ui.inputA6r_appuis.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e6")
        elif name == "boutonA6_travee":
            title = "A6 (en travee)"
            Ast = float(self.ui.inputA6t_travee.text())
            Asr = self.ui.inputA6r_travee.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e6")
        
            
        dialog = DetailsAciersReelsDialog(title=title, Ast=Ast, Asr=Asr, e=e)
        if dialog.exec():
            real_section = dialog.get_selected_steel()
            if real_section:
                if title == "A1 (en appuis)":
                    self.ui.inputA1r_appuis.setText(real_section)
                elif title == "A1 (en travee)":
                    self.ui.inputA1r_travee.setText(real_section)
                elif title == "A4 (en appuis)":
                    self.ui.inputA4r_appuis.setText(real_section)
                elif title == "A4 (en travee)":
                    self.ui.inputA4r_travee.setText(real_section)
                elif title == "A5 (en appuis)":
                    self.ui.inputA5r_appuis.setText(real_section)
                elif title == "A5 (en travee)":
                    self.ui.inputA5r_travee.setText(real_section)
                elif title == "A6 (en appuis)":
                    self.ui.inputA6r_appuis.setText(real_section)
                elif title == "A6 (en travee)":
                    self.ui.inputA6r_travee.setText(real_section)
                
            
    def results(self): 
        return {
            "A6rp_travee":self.ui.inputA6r_travee.text(),
            "A6rp_appuis":self.ui.inputA6r_appuis.text(),
            "A5rp_travee":self.ui.inputA5r_travee.text(),
            "A5rp_appuis":self.ui.inputA5r_appuis.text(),
            "A4rp_travee":self.ui.inputA4r_travee.text(),
            "A4rp_appuis":self.ui.inputA4r_appuis.text(),
            "A1rp_travee":self.ui.inputA1r_travee.text(),
            "A1rp_appuis":self.ui.inputA1r_appuis.text()
        }
    
    def start_check_inf_Amax(self):
        A6tp_travee = self.state.data["Ferraillage"]["Voile"].get("A6tp_travee")
        A6tp_appuis = self.state.data["Ferraillage"]["Voile"].get("A6tp_appuis")
        A5tp_travee = self.state.data["Ferraillage"]["Voile"].get("A5tp_travee")
        A5tp_appuis = self.state.data["Ferraillage"]["Voile"].get("A5tp_appuis")
        A4tp_travee = self.state.data["Ferraillage"]["Voile"].get("A4tp_travee")
        A4tp_appuis = self.state.data["Ferraillage"]["Voile"].get("A4tp_appuis")
        A1tp_travee = self.state.data["Ferraillage"]["Voile"].get("A1tp_travee")
        A1tp_appuis = self.state.data["Ferraillage"]["Voile"].get("A1tp_appuis")

        A6ts_travee = self.state.data["Ferraillage"]["Voile"].get("A6ts_travee")
        A6ts_appuis = self.state.data["Ferraillage"]["Voile"].get("A6ts_appuis")
        A5ts_travee = self.state.data["Ferraillage"]["Voile"].get("A5ts_travee")
        A5ts_appuis = self.state.data["Ferraillage"]["Voile"].get("A5ts_appuis")    
        A4ts_travee = self.state.data["Ferraillage"]["Voile"].get("A4ts_travee")
        A4ts_appuis = self.state.data["Ferraillage"]["Voile"].get("A4ts_appuis")  
        A1ts_travee = self.state.data["Ferraillage"]["Voile"].get("A1ts_travee")
        A1ts_appuis = self.state.data["Ferraillage"]["Voile"].get("A1ts_appuis")

        Somme_aciers_1 = max(A1tp_appuis + A1ts_appuis , A1tp_travee + A1ts_travee ) 
        Somme_aciers_4 = max(A4tp_appuis + A4ts_appuis , A4tp_travee + A4ts_travee )  
        Somme_aciers_5 = max(A5tp_appuis + A5ts_appuis , A5tp_travee + A5ts_travee ) 
        Somme_aciers_6 = max(A6tp_appuis + A6ts_appuis, A6tp_travee + A6ts_travee ) 

        if Somme_aciers_1  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e1") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 1 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_4  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e4") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 4 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_5  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e5") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 5 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_6  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e6") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 6 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        
    def closeEvent(self,event):  
        A6rp_travee = self.ui.inputA6r_travee.text()
        A6rp_appuis = self.ui.inputA6r_appuis.text()
        A5rp_travee = self.ui.inputA5r_travee.text()
        A5rp_appuis = self.ui.inputA5r_appuis.text()
        A4rp_travee = self.ui.inputA4r_travee.text()
        A4rp_appuis = self.ui.inputA4r_appuis.text()
        A1rp_travee = self.ui.inputA1r_travee.text()
        A1rp_appuis = self.ui.inputA1r_appuis.text()
        
        if not A6rp_travee or not A6rp_appuis or not A1rp_travee or not A1rp_appuis or not A5rp_travee or not A5rp_appuis or not A4rp_travee or not A4rp_appuis :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reéls des aciers principaux dans chaque niveau de ferraillage ")
            event.ignore()
            return
        
        A6rs_travee = self.state.data["Ferraillage"]["Voile"].get("A6rs_travee")
        A6rs_appuis = self.state.data["Ferraillage"]["Voile"].get("A6rs_appuis")
        A5rs_travee = self.state.data["Ferraillage"]["Voile"].get("A5rs_travee")
        A5rs_appuis = self.state.data["Ferraillage"]["Voile"].get("A5rs_appuis")    
        A4rs_travee = self.state.data["Ferraillage"]["Voile"].get("A4rs_travee")
        A4rs_appuis = self.state.data["Ferraillage"]["Voile"].get("A4rs_appuis") 
        A1rs_travee = self.state.data["Ferraillage"]["Voile"].get("A1rs_travee")
        A1rs_appuis = self.state.data["Ferraillage"]["Voile"].get("A1rs_appuis")
        A6ts_travee = self.state.data["Ferraillage"]["Voile"].get("A6ts_travee")
        A6ts_appuis = self.state.data["Ferraillage"]["Voile"].get("A6ts_appuis")
        A5ts_travee = self.state.data["Ferraillage"]["Voile"].get("A5ts_travee")
        A5ts_appuis = self.state.data["Ferraillage"]["Voile"].get("A5ts_appuis")    
        A4ts_travee = self.state.data["Ferraillage"]["Voile"].get("A4ts_travee")
        A4ts_appuis = self.state.data["Ferraillage"]["Voile"].get("A4ts_appuis") 
        A1ts_travee = self.state.data["Ferraillage"]["Voile"].get("A1ts_travee")
        A1ts_appuis = self.state.data["Ferraillage"]["Voile"].get("A1ts_appuis")
        
        if (not A6rs_travee and A6ts_travee != 0) or (not A6rs_appuis and A6ts_appuis != 0) or (not A5rs_travee and A5ts_travee != 0) or (not A5rs_appuis and A5ts_appuis != 0) or (not A4rs_travee and A4ts_travee != 0) or (not A4rs_appuis and A4ts_appuis != 0) or (not A1rs_travee and A1ts_travee != 0) or (not A1rs_appuis and A1ts_appuis != 0) :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reéls des aciers secondaires dans chaque niveau de ferraillage ")
            event.ignore()
            return

        A6rp_travee = calc_acier_par_nomenclature(A6rp_travee)
        A6rp_appuis = calc_acier_par_nomenclature(A6rp_appuis)
        A5rp_travee = calc_acier_par_nomenclature(A5rp_travee)
        A5rp_appuis = calc_acier_par_nomenclature(A5rp_appuis)
        A4rp_travee = calc_acier_par_nomenclature(A4rp_travee)
        A4rp_appuis = calc_acier_par_nomenclature(A4rp_appuis)
        A1rp_travee = calc_acier_par_nomenclature(A1rp_travee)
        A1rp_appuis = calc_acier_par_nomenclature(A1rp_appuis)
        
        A6rs_travee = calc_acier_par_nomenclature(A6rs_travee)
        A6rs_appuis = calc_acier_par_nomenclature(A6rs_appuis)
        A5rs_travee = calc_acier_par_nomenclature(A5rs_travee)
        A5rs_appuis = calc_acier_par_nomenclature(A5rs_appuis)    
        A4rs_travee = calc_acier_par_nomenclature(A4rs_travee)
        A4rs_appuis = calc_acier_par_nomenclature(A4rs_appuis) 
        A1rs_travee = calc_acier_par_nomenclature(A1rs_travee)
        A1rs_appuis = calc_acier_par_nomenclature(A1rs_appuis)
        
        Somme_aciers_1 = max(A1rp_travee + A1rs_travee  , A1rp_appuis  + A1rs_appuis )
        Somme_aciers_4 = max(A4rp_travee + A4rs_travee , A4rs_appuis + A4rp_appuis) 
        Somme_aciers_5 = max(A5rp_travee + A5rs_travee , A5rs_appuis + A5rp_appuis)  
        Somme_aciers_6 = max(A6rp_travee + A6rs_travee , A6rs_appuis + A6rp_appuis) 

        if Somme_aciers_1  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e1") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 1 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_4  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e4") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 4 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_5  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e5") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 5 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        if Somme_aciers_6  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e6") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 6 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
        
        self.state.update("Ferraillage",self.results(),"Voile")
        event.accept()      
        
    
    def on_radio_selected(self):
        self.state.update("Ferraillage",self.results(),"Voile") 
        radio = self.sender()
        if radio.isChecked():
            self.accept()
            self.callback(radio.text())
    
        

    
