from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, Qt, QTimer
from pathlib import Path
import sys
import math
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.generated.geo2comp import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.utils.validators import float_validator

class Geo2Dialog(QDialog):
    def __init__(self, state, callback, is_new_project, manager):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setFixedSize(574, 522)
        self.ui.pushButtonSuivant.setDefault(True)
            
        self.state = state
        self.callback = callback
        self.is_new_project = is_new_project
        self.manager = manager
            
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.enable_disable_end_button()
        self.init_validators()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/icon-géométrie-dalot.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Géométrie de l'ouvrage (2 compartiments)")
    
    def init_from_state(self):
        if self.state.data["Géométrie"].get("hauteur_ouverture"):
            self.ui.inputH.setText(str(self.state.data["Géométrie"].get("hauteur_ouverture")))
        
        if self.state.data["Géométrie"].get("largeur_ouverture"):
            self.ui.inputL.setText(str(self.state.data["Géométrie"].get("largeur_ouverture")))
            
        if self.state.data["Géométrie"].get("epaisseur_tablier"):
            self.ui.input_et.setText(str(self.state.data["Géométrie"].get("epaisseur_tablier")))
            
        if self.state.data["Géométrie"].get("epaisseur_radier"):
            self.ui.input_er.setText(str(self.state.data["Géométrie"].get("epaisseur_radier")))
            
        if self.state.data["Géométrie"].get("epaisseur_piedroit"):
            self.ui.input_ep.setText(str(self.state.data["Géométrie"].get("epaisseur_piedroit")))
            
        if self.state.data["Géométrie"].get("valeurs_predimensionnees"):
            self.ui.checkBoxPredimensionnement.setCheckState(Qt.CheckState.Checked)
            self.ui.input_ep.setReadOnly(True)
            self.ui.input_ep.setStyleSheet(u"background: #d0d0d0;")
            self.ui.input_er.setReadOnly(True)
            self.ui.input_er.setStyleSheet(u"background: #d0d0d0;")
            self.ui.input_et.setReadOnly(True)
            self.ui.input_et.setStyleSheet(u"background: #d0d0d0;")
        
    def init_validators(self):
        self.ui.inputH.setValidator(float_validator)
        self.ui.inputL.setValidator(float_validator)
        self.ui.input_et.setValidator(float_validator)
        self.ui.input_er.setValidator(float_validator)
        self.ui.input_ep.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.checkBoxPredimensionnement.checkStateChanged.connect(self.predimensionner)
        self.ui.pushButtonSuivant.clicked.connect(self.validate)
        self.ui.pushButtonTerminer.clicked.connect(self.end_validate)
        self.ui.pushButtonPrecedent.clicked.connect(self.go_previous)
        self.ui.comboBoxNombreOuvertures.currentIndexChanged.connect(self.change_type)
        
    def predimensionner(self,state):
        if state == Qt.CheckState.Checked:
            if not self.ui.inputL.text() or float(self.ui.inputL.text()) == 0.0 or not self.ui.inputH.text() or float(self.ui.inputH.text()) == 0.0  :
                QMessageBox.warning(self, "Informations manquantes", "Veuillez préciser la largeur d'ouverture du dalot")
                self.ui.checkBoxPredimensionnement.setCheckState(Qt.CheckState.Unchecked)
                return
            
            else:
                self.ui.input_ep.setReadOnly(True)
                self.ui.input_ep.setStyleSheet(u"background: #d0d0d0;")
                self.ui.input_et.setReadOnly(True)
                self.ui.input_et.setStyleSheet(u"background: #d0d0d0;")
                self.ui.input_er.setReadOnly(True)
                self.ui.input_er.setStyleSheet(u"background: #d0d0d0;")
                l = float(self.ui.inputL.text())
                biais = self.state.data["Voie portée"].get("biais_franchissement",100) * ( math.pi / 200)
                ouverture_biaise = round(float(self.ui.inputL.text()) / math.sin(biais),3)
                H = float(self.state.data["Chaussée"].get("hauteur_remblai",0))
                if self.state.data["Chaussée"].get("largeur_trottoir_droit"):
                    e0_tablier = round(0.08 + l/26 , 2)
                    e0_piedroit = round(0.18 + l/45.5 , 2)
                    if self.state.data["Terrains"].get("module_sol",2) < 10:
                        e0_radier = round(0.10 + l/25 , 2)
                    elif self.state.data["Terrains"].get("module_sol",2) < 25:
                        e0_radier = round(0.15 + l/32 , 2)
                    elif self.state.data["Terrains"].get("module_sol",2) < 50:
                        e0_radier = round(0.23 + l/69 , 2)
                    else:
                        e0_radier = round(0.22 + l/74 , 2)
                else:
                    e0_tablier = round(0.08 + l/23 , 2)
                    e0_piedroit = round(0.21 + l/45.5 , 2)
                    if self.state.data["Terrains"].get("module_sol",2) < 10:
                        e0_radier = round(0.12 + l/25 , 2)
                    elif self.state.data["Terrains"].get("module_sol",2) < 25:
                        e0_radier = round(0.13 + l/27 , 2)
                    elif self.state.data["Terrains"].get("module_sol",2) < 50:
                        e0_radier = round(0.21 + l/46.5 , 2)
                    else:
                        e0_radier = round(0.22 + l/66.5 , 2)
                    
                if H > 0 :
                    et = round(e0_tablier * math.sqrt(1 + (H* ouverture_biaise **2)/(2000*e0_tablier)),2)
                    er = round(e0_radier * math.sqrt(1 + (H* ouverture_biaise **2)/(2000*e0_radier)),2)
                    ep = round(e0_piedroit * math.sqrt(1 + (H* ouverture_biaise **2)/(2000*e0_piedroit)),2)
                else:
                    et = e0_tablier
                    er = e0_radier
                    ep = e0_piedroit
                    
                if et < 0.2:
                    et = 0.2
                if er < 0.2:
                    er = 0.2
                if ep < 0.2:
                    ep = 0.2
                et_corrected = self.correct_thicknesses(et,"Tablier")
                er_corrected = self.correct_thicknesses(er,"Radier")
                ep_corrected = self.correct_thicknesses(ep,"Piédroit")
                
                self.ui.input_et.setText(str(et_corrected))
                self.ui.input_er.setText(str(er_corrected))
                self.ui.input_ep.setText(str(ep_corrected))
                
                return {
                    "et":et,
                    "er":er,
                    "ep":ep,
                    "et_corrected":et_corrected,
                    "er_corrected":er_corrected,
                    "ep_corrected":ep_corrected
                }
        elif state == Qt.CheckState.Unchecked:
            self.ui.input_ep.setReadOnly(False)
            self.ui.input_ep.setStyleSheet(u"background: #ffff;")
            self.ui.input_et.setReadOnly(False)
            self.ui.input_et.setStyleSheet(u"background: #ffff;")
            self.ui.input_er.setReadOnly(False)
            self.ui.input_er.setStyleSheet(u"background: #ffff;")
            return {}
            
    def correct_thicknesses(self,e,part):
        l = float(self.ui.inputL.text())
        h = float(self.ui.inputH.text())
        if part == "Tablier" or part == "Radier":
            if l/10 <= 0.2:
                return 0.2
            if e <= l/12:
                min_range = math.ceil(100 * l/12)
                max_range = math.ceil(100 * l /10)
                
                for i in range(min_range,max_range + 1):
                    if i%5 == 0:
                        return round(i/100, 2)
            
            elif l/12 < e and e < l/10 :
                min_range = math.ceil(100 * e)
                max_range = math.ceil(100 * l /10)
                
                for i in range(min_range,max_range + 1):
                    if i%5 == 0:
                        return round(i/100, 2)
                
            elif e >= l/10:
                i = math.ceil(100 * l /10)
                return round(i/100, 2)
            
        elif part == "Piédroit":
            if h/10 <= 0.2:
                return 0.2
            if e <= h/12:
                min_range = math.ceil(100 * h/12 )
                max_range = math.ceil(100 * h /10)
                
                for i in range(min_range,max_range + 1):
                    if i%5 == 0:
                        return round(i/100, 2)
                    
            elif h/12 < e and e < h/10 :
                min_range = math.ceil(100 * e)
                max_range = math.ceil(100 * h /10)
                
                for i in range(min_range,max_range + 1):
                    if i%5 == 0:
                        return round(i/100, 2)
                
            elif e >= h/10:
                i = math.ceil(100 * h /10)
                return round(i/100, 2)
            
    def results(self):
        valeurs_predimensionnees = self.predimensionner(self.ui.checkBoxPredimensionnement.checkState()) 
        return {
            "nombre_ouvertures":2,
            "epaisseur_tablier":float(self.ui.input_et.text()) if self.ui.input_et.text() else 0,
            "epaisseur_tablier_non_corrigee":valeurs_predimensionnees.get("et",0),
            "epaisseur_radier":float(self.ui.input_er.text()) if self.ui.input_er.text() else 0,
            "epaisseur_radier_non_corrigee":valeurs_predimensionnees.get("er",0),
            "epaisseur_piedroit": float(self.ui.input_ep.text()) if self.ui.input_ep.text() else 0,
            "epaisseur_piedroit_non_corrigee":valeurs_predimensionnees.get("ep",0),
            "hauteur_ouverture":float(self.ui.inputH.text()) if self.ui.inputH.text() else 0,
            "largeur_ouverture":float(self.ui.inputL.text()) if self.ui.inputL.text() else 0,
            "valeurs_predimensionnees": self.ui.checkBoxPredimensionnement.checkState() == Qt.CheckState.Checked
        }
            
    def validate(self):
        if not self.ui.inputH.text() or not self.ui.inputL.text() or not self.ui.input_et.text() or not self.ui.input_ep.text() or not self.ui.input_er.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            return
        
        if float(self.ui.inputH.text()) == 0.0 or float(self.ui.inputL.text()) == 0.0 or float(self.ui.input_et.text()) == 0.0 or float(self.ui.input_ep.text()) == 0.0 or float(self.ui.input_er.text()) == 0.0 :
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            return
        
        if self.is_new_project:
            self.state.update("Géométrie",self.results())
        else:
            self.needs_recalculation(wait_until=True)
        self.accept()
        self.manager.next()
        
    def go_previous(self):
        if self.is_new_project:
            self.state.update("Géométrie",self.results())
        else:
            self.needs_recalculation(wait_until=True)
        self.accept()
        self.manager.previous()
    
    def end_validate(self):
        if not self.ui.inputH.text() or not self.ui.inputL.text() or not self.ui.input_et.text() or not self.ui.input_ep.text() or not self.ui.input_er.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            return
        
        if float(self.ui.inputH.text()) == 0.0 or float(self.ui.inputL.text()) == 0.0 or float(self.ui.input_et.text()) == 0.0 or float(self.ui.input_ep.text()) == 0.0 or float(self.ui.input_er.text()) == 0.0 :
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            return
        
        if self.is_new_project:
            self.state.update("Géométrie",self.results())
        else:
            self.needs_recalculation()
        self.accept()
        if self.state.data.get("WaitForRemakeCanvas"):        
            self.state.update("WaitForRemakeCanvas",False) 
            QTimer.singleShot(1000, self.manager.parent.update_canvas_)

    def closeEvent(self,event):
        if not self.ui.inputH.text() or not self.ui.inputL.text() or not self.ui.input_et.text() or not self.ui.input_ep.text() or not self.ui.input_er.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            event.ignore()
            return
        
        if float(self.ui.inputH.text()) == 0.0 or float(self.ui.inputL.text()) == 0.0 or float(self.ui.input_et.text()) == 0.0 or float(self.ui.input_ep.text()) == 0.0 or float(self.ui.input_er.text()) == 0.0 :
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            event.ignore()
            return

        if self.is_new_project:
            self.state.update("Géométrie",self.results())
            self.accept()
            self.manager.next()
        else:
            self.needs_recalculation()
            event.accept()
            if self.state.data.get("WaitForRemakeCanvas"):        
                self.state.update("WaitForRemakeCanvas",False) 
                QTimer.singleShot(1000, self.manager.parent.update_canvas_)
         
    def change_type(self, index):
        selected = int(self.ui.comboBoxNombreOuvertures.currentText())
        if selected != self.state.data["Géométrie"].get("nombre_ouvertures"):
            self.accept()
            self.callback(selected)
    
    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.pushButtonTerminer.setEnabled(False)
        else:
            self.ui.pushButtonTerminer.setEnabled(True)
            self.ui.pushButtonTerminer.setDefault(True)
        
    def needs_recalculation(self, wait_until=False):
        if float(self.ui.inputL.text()) != self.state.data["Géométrie"].get("largeur_ouverture") \
            or float(self.ui.inputH.text()) != self.state.data["Géométrie"].get("hauteur_ouverture") \
            or float(self.ui.input_et.text()) != self.state.data["Géométrie"].get("epaisseur_tablier") \
            or float(self.ui.input_er.text()) != self.state.data["Géométrie"].get("epaisseur_radier") \
            or float(self.ui.input_ep.text()) != self.state.data["Géométrie"].get("epaisseur_piedroit") \
            or 2 != self.state.data["Géométrie"].get("nombre_ouvertures") : 
                self.state.update("NeedRecalculation",True,"Bilans")
                self.state.update("NeedRecalculation",True,"Ferraillage")
                self.state.update("NeedRecalculation",True,"Vérifications")
                self.state.update("Géométrie",self.results())
                if wait_until:
                    self.state.update("WaitForRemakeCanvas",True)
                else:
                    self.state.update("WaitForRemakeCanvas",False)
                    QTimer.singleShot(1000, self.manager.parent.update_canvas_) 

        else: 
            self.state.update("NeedRecalculation",False,"Bilans")
            self.state.update("NeedRecalculation",False,"Ferraillage")
            self.state.update("NeedRecalculation",False,"Vérifications")
            self.state.update("WaitForRemakeCanvas",False)
            self.state.update("Géométrie",self.results())
