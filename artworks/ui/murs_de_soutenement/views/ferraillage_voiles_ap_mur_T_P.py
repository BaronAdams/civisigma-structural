from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, Qt, QTimer
import sys
import re
import math
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.ferraillage_voiles_ap_mur_T_P import Ui_Dialog
from artworks.ui.murs_de_soutenement.views.details_aciers_reels import DetailsAciersReelsDialog

def calc_acier_par_nomenclature(A):
    match = re.match(r"(\d*)HA(\d+)",A)
    n,d = match.group(1), match.group(2)
            
    real_sec = int(n) * math.pi * (int(d)/10)**2 / 4
    return round(real_sec, 2)

class AciersPrincipauxVoileMur_T_P(QDialog):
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
        A6tp = self.state.data["Ferraillage"]["Voile"].get("A6tp")
        A6t_min = self.state.data["Ferraillage"]["Voile"].get("A6t_min")
        if A6tp and A6t_min :
            if A6tp < A6t_min:
                self.ui.inputA6t.setText(str(A6t_min))
            else:
                self.ui.inputA6t.setText(str(A6tp))
                
        if self.state.data["Ferraillage"]["Voile"].get("A6rp"):
            self.ui.inputA6r.setText(str(self.state.data["Ferraillage"]["Voile"].get("A6rp")))
        
        
        A5tp = self.state.data["Ferraillage"]["Voile"].get("A5tp")
        A5t_min = self.state.data["Ferraillage"]["Voile"].get("A5t_min")
        if A5tp and A5t_min :
            if A5tp < A5t_min:
                self.ui.inputA5t.setText(str(A5t_min))
            else:
                self.ui.inputA5t.setText(str(A5tp))
        if self.state.data["Ferraillage"]["Voile"].get("A5rp"):
            self.ui.inputA5r.setText(str(self.state.data["Ferraillage"]["Voile"].get("A5rp")))
        
        A4tp = self.state.data["Ferraillage"]["Voile"].get("A4tp")
        A4t_min = self.state.data["Ferraillage"]["Voile"].get("A4t_min")
        if A4tp and A4t_min :
            if A4tp < A4t_min:
                self.ui.inputA4t.setText(str(A4t_min))
            else:
                self.ui.inputA4t.setText(str(A4tp))
        if self.state.data["Ferraillage"]["Voile"].get("A4rp"):
            self.ui.inputA4r.setText(str(self.state.data["Ferraillage"]["Voile"].get("A4rp")))
        
        A1tp = self.state.data["Ferraillage"]["Voile"].get("A1tp")
        A1t_min = self.state.data["Ferraillage"]["Voile"].get("A1t_min")
        if A1tp and A1t_min :
            if A1tp < A1t_min:
                self.ui.inputA1t.setText(str(A1t_min))
            else:
                self.ui.inputA1t.setText(str(A1tp))
        if self.state.data["Ferraillage"]["Voile"].get("A1rp"):
            self.ui.inputA1r.setText(str(self.state.data["Ferraillage"]["Voile"].get("A1rp")))
        
        
    def connect_slots(self):
        self.ui.radioButtonAs.toggled.connect(self.on_radio_selected)
        self.ui.radioButtonAp.toggled.connect(self.on_radio_selected)
        self.ui.boutonA1.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA4.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA5.clicked.connect(self.open_details_aciers_reels)
        self.ui.boutonA6.clicked.connect(self.open_details_aciers_reels)
    
    def open_details_aciers_reels(self):
        button = self.sender()
        name = button.objectName()
        if name == "boutonA1":
            title = "A1"
            Ast = float(self.ui.inputA1t.text())
            Asr = self.ui.inputA1r.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e1")
        elif name == "boutonA4":
            title = "A4"
            Ast = float(self.ui.inputA4t.text())
            Asr = self.ui.inputA4r.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e4")
        elif name == "boutonA5":
            title = "A5"
            Ast = float(self.ui.inputA5t.text())
            Asr = self.ui.inputA5r.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e5")
        elif name == "boutonA6":
            title = "A6"
            Ast = float(self.ui.inputA6t.text())
            Asr = self.ui.inputA6r.text()
            e = self.state.data["Ferraillage"]["Voile"].get("e6")
            
        dialog = DetailsAciersReelsDialog(title=title, Ast=Ast, Asr=Asr, e=e)
        if dialog.exec():
            real_section = dialog.get_selected_steel()
            if real_section:
                if title == "A1":
                    self.ui.inputA1r.setText(real_section)
                elif title == "A4":               
                    self.ui.inputA4r.setText(real_section)
                elif title == "A5":               
                    self.ui.inputA5r.setText(real_section)
                elif title == "A6":               
                    self.ui.inputA6r.setText(real_section)
            
    def results(self): 
        return {
            # "A6tp":float(self.ui.inputA6t.text()),
            "A6rp":self.ui.inputA6r.text(),
            # "A5tp":float(self.ui.inputA5t.text()) ,
            "A5rp":self.ui.inputA5r.text(),
            # "A4tp":float(self.ui.inputA4t.text()) ,
            "A4rp":self.ui.inputA4r.text(),
            # "A1tp":float(self.ui.inputA1t.text()) ,
            "A1rp":self.ui.inputA1r.text()
        }
    
    def start_check_inf_Amax(self):
        A6rp = self.state.data["Ferraillage"]["Voile"].get("A6rp")
        A5rp = self.state.data["Ferraillage"]["Voile"].get("A5rp")
        A4rp = self.state.data["Ferraillage"]["Voile"].get("A4rp")
        A1rp = self.state.data["Ferraillage"]["Voile"].get("A1rp")
        A6rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A6rs_hfar")
        A6rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A6rs_vfav")
        A6rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A6rs_hfav")
        A5rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A5rs_hfar")
        A5rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A5rs_vfav")
        A5rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A5rs_hfav")     
        A4rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A4rs_hfar")
        A4rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A4rs_vfav")
        A4rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A4rs_hfav")  
        A1rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A1rs_hfar")
        A1rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A1rs_vfav")
        A1rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A1rs_hfav")
        
        
        A6tp = self.state.data["Ferraillage"]["Voile"].get("A6tp")
        A5tp = self.state.data["Ferraillage"]["Voile"].get("A5tp")
        A4tp = self.state.data["Ferraillage"]["Voile"].get("A4tp")
        A1tp = self.state.data["Ferraillage"]["Voile"].get("A1tp")
        A6ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A6ts_hfar")
        A6ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A6ts_vfav")
        A6ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A6ts_hfav")
        A5ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A5ts_hfar")
        A5ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A5ts_vfav")
        A5ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A5ts_hfav")     
        A4ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A4ts_hfar")
        A4ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A4ts_vfav")
        A4ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A4ts_hfav")  
        A1ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A1ts_hfar")
        A1ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A1ts_vfav")
        A1ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A1ts_hfav")
        
        if not A6rp or not A1rp or not A5rp or not A4rp or not A6rs_hfar or not A6rs_vfav or not A6rs_hfav or not A5rs_hfar or not A5rs_vfav or not A5rs_hfav or not A4rs_hfar or not A4rs_vfav or not A4rs_hfav or not A1rs_hfar or not A1rs_vfav or not A1rs_hfav :
            Somme_aciers_1 = round(A1tp + A1ts_hfar + A1ts_vfav + A1ts_hfav, 2) 
            Somme_aciers_4 = round(A4tp + A4ts_hfar + A4ts_vfav + A4ts_hfav, 2)
            Somme_aciers_5 = round(A5tp + A5ts_hfar + A5ts_vfav + A5ts_hfav, 2) 
            Somme_aciers_6 = round(A6tp + A6ts_hfar + A6ts_vfav + A6ts_hfav, 2)
        else:
            A6rp = calc_acier_par_nomenclature(A6rp)
            A5rp = calc_acier_par_nomenclature(A5rp)
            A4rp = calc_acier_par_nomenclature(A4rp)
            A1rp = calc_acier_par_nomenclature(A1rp)
            
            A6rs_hfar = calc_acier_par_nomenclature(A6rs_hfar)
            A6rs_vfav = calc_acier_par_nomenclature(A6rs_vfav)
            A6rs_hfav = calc_acier_par_nomenclature(A6rs_hfav)
            A5rs_hfar = calc_acier_par_nomenclature(A5rs_hfar)
            A5rs_vfav = calc_acier_par_nomenclature(A5rs_vfav)
            A5rs_hfav = calc_acier_par_nomenclature(A5rs_hfav)     
            A4rs_hfar = calc_acier_par_nomenclature(A4rs_hfar)
            A4rs_vfav = calc_acier_par_nomenclature(A4rs_vfav)
            A4rs_hfav = calc_acier_par_nomenclature(A4rs_hfav)  
            A1rs_hfar = calc_acier_par_nomenclature(A1rs_hfar)
            A1rs_vfav = calc_acier_par_nomenclature(A1rs_vfav)
            A1rs_hfav = calc_acier_par_nomenclature(A1rs_hfav)
            
            Somme_aciers_1 = round(A1rp + A1rs_hfar + A1rs_vfav + A1rs_hfav, 2) 
            Somme_aciers_4 = round(A4rp + A4rs_hfar + A4rs_vfav + A4rs_hfav,2) 
            Somme_aciers_5 = round(A5rp + A5rs_hfar + A5rs_vfav + A5rs_hfav,2) 
            Somme_aciers_6 = round(A6rp + A6rs_hfar + A6rs_vfav + A6rs_hfav,2)  

        print("Somme des aciers dans la section 1 : ",Somme_aciers_1," cm²")
        print("Somme des aciers dans la section 4 : ",Somme_aciers_4," cm²")
        print("Somme des aciers dans la section 5 : ",Somme_aciers_5," cm²")
        print("Somme des aciers dans la section 6 : ",Somme_aciers_6," cm²")
        print("Epaisseur dans la section 1 ",self.state.data["Ferraillage"]["Voile"].get("e1")," cm")
        
        if Somme_aciers_1  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e1") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 1 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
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
        if Somme_aciers_6  > 0.04 * 100 * self.state.data["Ferraillage"]["Voile"].get("e6") :
            QMessageBox.warning(self, "Erreur", "Non respect des dispositions constructives dans la section 6 ! Vous pouvez resoudre le problème en augmentant l'epaisseur du mur ")
            self.accept()
            return
        
    def closeEvent(self,event):  
        A6rp = self.ui.inputA6r.text()
        A5rp = self.ui.inputA5r.text()
        A4rp = self.ui.inputA4r.text()
        A1rp = self.ui.inputA1r.text()
        
        if not A6rp or not A1rp or not A5rp or not A4rp :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reéls des aciers principaux dans chaque niveau de ferraillage ")
            event.ignore()
            return
        
        A6rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A6rs_hfar")
        A6rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A6rs_vfav")
        A6rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A6rs_hfav")
        A5rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A5rs_hfar")
        A5rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A5rs_vfav")
        A5rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A5rs_hfav")     
        A4rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A4rs_hfar")
        A4rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A4rs_vfav")
        A4rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A4rs_hfav")  
        A1rs_hfar = self.state.data["Ferraillage"]["Voile"].get("A1rs_hfar")
        A1rs_vfav = self.state.data["Ferraillage"]["Voile"].get("A1rs_vfav")
        A1rs_hfav = self.state.data["Ferraillage"]["Voile"].get("A1rs_hfav")
        A6ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A6ts_hfar")
        A6ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A6ts_vfav")
        A6ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A6ts_hfav")
        A5ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A5ts_hfar")
        A5ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A5ts_vfav")
        A5ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A5ts_hfav")     
        A4ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A4ts_hfar")
        A4ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A4ts_vfav")
        A4ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A4ts_hfav")  
        A1ts_hfar = self.state.data["Ferraillage"]["Voile"].get("A1ts_hfar")
        A1ts_vfav = self.state.data["Ferraillage"]["Voile"].get("A1ts_vfav")
        A1ts_hfav = self.state.data["Ferraillage"]["Voile"].get("A1ts_hfav")
        
        if (not A6rs_hfar and A6ts_hfar != 0) or (not A6rs_vfav and A6ts_vfav != 0) or (not A6rs_hfav and A6ts_hfav != 0) or (not A5rs_hfar and A5ts_hfar != 0) or (not A5rs_vfav and A5ts_vfav != 0) or (not A5rs_hfav and A5ts_hfav != 0) or (not A4rs_hfar and A4ts_hfar != 0) or (not A4rs_vfav and A4ts_vfav != 0) or (not A4rs_hfav and A4ts_hfav != 0) or (not A1rs_hfar and A1ts_hfar != 0) or (not A1rs_vfav and A1ts_vfav != 0) or (not A1rs_hfav and A1ts_hfav != 0) :
            QMessageBox.warning(self, "Erreur", "Vous devez choisir les sections reéls des aciers secondaires dans chaque niveau de ferraillage ")
            event.ignore()
            return

        A6rp = calc_acier_par_nomenclature(A6rp)
        A5rp = calc_acier_par_nomenclature(A5rp)
        A4rp = calc_acier_par_nomenclature(A4rp)
        A1rp = calc_acier_par_nomenclature(A1rp)
        
        A6rs_hfar = calc_acier_par_nomenclature(A6rs_hfar)
        A6rs_vfav = calc_acier_par_nomenclature(A6rs_vfav)
        A6rs_hfav = calc_acier_par_nomenclature(A6rs_hfav)
        A5rs_hfar = calc_acier_par_nomenclature(A5rs_hfar)
        A5rs_vfav = calc_acier_par_nomenclature(A5rs_vfav)
        A5rs_hfav = calc_acier_par_nomenclature(A5rs_hfav)     
        A4rs_hfar = calc_acier_par_nomenclature(A4rs_hfar)
        A4rs_vfav = calc_acier_par_nomenclature(A4rs_vfav)
        A4rs_hfav = calc_acier_par_nomenclature(A4rs_hfav)  
        A1rs_hfar = calc_acier_par_nomenclature(A1rs_hfar)
        A1rs_vfav = calc_acier_par_nomenclature(A1rs_vfav)
        A1rs_hfav = calc_acier_par_nomenclature(A1rs_hfav)
        
        Somme_aciers_1 = round(A1rp + A1rs_hfar + A1rs_vfav + A1rs_hfav, 2) 
        Somme_aciers_4 = round(A4rp + A4rs_hfar + A4rs_vfav + A4rs_hfav,2) 
        Somme_aciers_5 = round(A5rp + A5rs_hfar + A5rs_vfav + A5rs_hfav,2) 
        Somme_aciers_6 = round(A6rp + A6rs_hfar + A6rs_vfav + A6rs_hfav,2) 

        print("Somme des aciers dans la section 1 : ",Somme_aciers_1," cm²")
        print("Somme des aciers dans la section 4 : ",Somme_aciers_4," cm²")
        print("Somme des aciers dans la section 5 : ",Somme_aciers_5," cm²")
        print("Somme des aciers dans la section 6 : ",Somme_aciers_6," cm²")
        
        print("Epaisseur dans la section 1 ",self.state.data["Ferraillage"]["Voile"].get("e1")," cm")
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
        
    # def showEvent(self,event):
    #     super().showEvent(event)
    #     self.start_check_inf_Amax()
        
    def on_radio_selected(self):
        self.state.update("Ferraillage",self.results(),"Voile") 
        radio = self.sender()
        if radio.isChecked():
            self.accept()
            self.callback(radio.text())
    
        

    
