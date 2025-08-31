from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, Qt, QTimer
import sys
import math
from pathlib import Path
# current_dir = Path(__file__).parent
from artworks.ui.murs_de_soutenement.generated.geomurpoids import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.utils.validators import float_validator

class GeoMurPoids(QDialog):
    def __init__(self, state, callback, is_new_project, manager):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.boutonSuivant.setDefault(True)
        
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
        self.setWindowTitle("Géométrie Mur Poids")
    
    def init_from_state(self):
        if self.state.data["Géométrie"].get("hauteur_mur"):
            self.ui.inputHt.setText(str(self.state.data["Géométrie"].get("hauteur_mur")))
        
        if self.state.data["Géométrie"].get("largeur_semelle"):
            self.ui.inputLs.setText(str(self.state.data["Géométrie"].get("largeur_semelle")))
            
        if self.state.data["Géométrie"].get("epaisseur_superieure_voile"):
            self.ui.inputEo.setText(str(self.state.data["Géométrie"].get("epaisseur_superieure_voile")))
            
        if self.state.data["Géométrie"].get("epaisseur_inferieure_voile"):
            self.ui.inputEr.setText(str(self.state.data["Géométrie"].get("epaisseur_inferieure_voile")))
            
        if self.state.data["Géométrie"].get("epaisseur_semelle"):
            self.ui.inputEs.setText(str(self.state.data["Géométrie"].get("epaisseur_semelle")))
            
        if self.state.data["Géométrie"].get("largeur_patin"):
            self.ui.inputLp.setText(str(self.state.data["Géométrie"].get("largeur_patin")))
            
        if self.state.data["Géométrie"].get("largeur_talon"):
            self.ui.inputLt.setText(str(self.state.data["Géométrie"].get("largeur_talon")))
            
        if self.state.data["Géométrie"].get("inclinaison_voile"):
            self.ui.inputLambda.setText(str(self.state.data["Géométrie"].get("inclinaison_voile")))
           
        if self.state.data["Géométrie"].get("longueur_mur"):
            self.ui.inputL.setText(str(self.state.data["Géométrie"].get("longueur_mur")))
        

    def init_validators(self):
        self.ui.inputEo.setValidator(float_validator)
        self.ui.inputEr.setValidator(float_validator)
        self.ui.inputEs.setValidator(float_validator)
        self.ui.inputHt.setValidator(float_validator)
        self.ui.inputLambda.setValidator(float_validator)
        self.ui.inputLp.setValidator(float_validator)
        self.ui.inputLs.setValidator(float_validator)
        self.ui.inputLt.setValidator(float_validator)
        self.ui.inputL.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.checkBoxPredimensionnement.checkStateChanged.connect(self.predimensionner)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.radioButtonMurL.toggled.connect(self.on_radio_selected)
        self.ui.radioButtonMurPoids.toggled.connect(self.on_radio_selected)
        self.ui.radioButtonMurT.toggled.connect(self.on_radio_selected)
        self.ui.radioButtonMurT_Contrefort.toggled.connect(self.on_radio_selected)
        self.ui.inputHt.textChanged.connect(self.calc_inclinaison)
        self.ui.inputEo.textChanged.connect(self.calc_inclinaison)
        self.ui.inputEs.textChanged.connect(self.calc_inclinaison)
        self.ui.inputEr.textChanged.connect(self.calc_inclinaison)
        self.ui.inputLp.textChanged.connect(self.calc_talon)
        self.ui.inputLs.textChanged.connect(self.calc_talon)
        self.ui.inputEr.textChanged.connect(self.calc_talon)
    
    def calc_inclinaison(self):
        if self.ui.inputHt.text() and self.ui.inputEo.text() and self.ui.inputEs.text() and self.ui.inputEr.text() :
            Ht = float(self.ui.inputHt.text())
            Eo = float(self.ui.inputEo.text())
            Es = float(self.ui.inputEs.text())
            Er = float(self.ui.inputEr.text())
            lamda_rad = math.atan((Er - Eo) / (Ht - Es))
            lamda = round(math.degrees(lamda_rad),2)
            self.ui.inputLambda.setText(str(lamda))
            
    def calc_talon(self):
        if self.ui.inputLp.text() and self.ui.inputLs.text() and self.ui.inputEr.text() :
            Lp = float(self.ui.inputLp.text())
            Ls = float(self.ui.inputLs.text())
            Er = float(self.ui.inputEr.text())
            Lt = round(Ls - Lp - Er,2)
            self.ui.inputLt.setText(str(Lt))
        
    def predimensionner(self,state):
        if state == Qt.CheckState.Checked:
            if not self.ui.inputHt.text() or float(self.ui.inputHt.text()) == 0.0:
                QMessageBox.warning(self, "Informations manquantes", "Veuillez préciser la hauteur totale du mur")
                self.ui.checkBoxPredimensionnement.setCheckState(Qt.CheckState.Unchecked)
                return
            
            else:
                self.ui.inputLs.setReadOnly(True)
                self.ui.inputLs.setStyleSheet(u"background: #d0d0d0;")
                self.ui.inputLp.setReadOnly(True)
                self.ui.inputLp.setStyleSheet(u"background: #d0d0d0;")
                self.ui.inputEo.setReadOnly(True)
                self.ui.inputEo.setStyleSheet(u"background: #d0d0d0;")
                self.ui.inputEs.setReadOnly(True)
                self.ui.inputEs.setStyleSheet(u"background: #d0d0d0;")
                self.ui.inputEr.setReadOnly(True)
                self.ui.inputEr.setStyleSheet(u"background: #d0d0d0;")
                
                Ht = float(self.ui.inputHt.text())
                Eo = max(round(Ht/24, 2), 0.2)
                Es = max(round(Ht/10, 2), 0.3)
                Er = max(round(Ht/10, 2), 0.3)
                Lp = round(Ht/10,2)
                Ls = round(0.6 * Ht, 2)
                Lt = round(Ls - Lp - Er,2)
                lamda_rad = math.atan((Er - Eo) / (Ht - Es))
                lamda = round(math.degrees(lamda_rad),2)
                
                self.ui.inputEo.setText(str(Eo))
                self.ui.inputEr.setText(str(Er))
                self.ui.inputEs.setText(str(Es))
                self.ui.inputLp.setText(str(Lp))
                self.ui.inputLt.setText(str(Lt))
                self.ui.inputLs.setText(str(Ls))
                self.ui.inputEs.setText(str(Es))
                self.ui.inputLambda.setText(str(lamda))

        elif state == Qt.CheckState.Unchecked:
            self.ui.inputLs.setReadOnly(False)
            self.ui.inputLs.setStyleSheet(u"background: #fffff;")
            self.ui.inputLp.setReadOnly(False)
            self.ui.inputLp.setStyleSheet(u"background: #fffff;")
            self.ui.inputEo.setReadOnly(False)
            self.ui.inputEo.setStyleSheet(u"background: #fffff;")
            self.ui.inputEs.setReadOnly(False)
            self.ui.inputEs.setStyleSheet(u"background: #fffff;")
            self.ui.inputEr.setReadOnly(False)
            self.ui.inputEr.setStyleSheet(u"background: #fffff;")
            
    def results(self):
        return {
            "type_mur":"Mur poids",
            "hauteur_mur":float(self.ui.inputHt.text()) if self.ui.inputHt.text() else 0,
            "largeur_semelle":float(self.ui.inputLs.text()) if self.ui.inputLs.text() else 0,
            "epaisseur_superieure_voile":float(self.ui.inputEo.text()) if self.ui.inputEo.text() else 0,
            "epaisseur_semelle": float(self.ui.inputEs.text()) if self.ui.inputEs.text() else 0,
            "largeur_patin": float(self.ui.inputLp.text()) if self.ui.inputLp.text() else 0,
            "largeur_talon": float(self.ui.inputLt.text()) if self.ui.inputLt.text() else 0,
            "epaisseur_inferieure_voile":float(self.ui.inputEr.text()) if self.ui.inputEr.text() else 0,
            "inclinaison_voile":float(self.ui.inputLambda.text()) if self.ui.inputLambda.text() else 0,
            "longueur_mur": float(self.ui.inputL.text()) if self.ui.inputL.text() else 0,
        }
            
    def validate(self):
        if not self.ui.inputHt.text() or not self.ui.inputLs.text() or not self.ui.inputL.text() or not self.ui.inputEo.text() or not self.ui.inputLp.text() or not self.ui.inputEs.text() or not self.ui.inputEr.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            return
        
        if float(self.ui.inputHt.text()) == 0.0 or float(self.ui.inputLs.text()) == 0.0 or float(self.ui.inputL.text()) == 0.0 or float(self.ui.inputEo.text()) == 0.0 or float(self.ui.inputLp.text()) == 0.0 or float(self.ui.inputEs.text()) == 0.0 or float(self.ui.inputEr.text()) == 0.0 :
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            return
        
        if self.is_new_project:
            self.state.update("Géométrie",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
        self.manager.next()

    def end_validate(self):
        if not self.ui.inputHt.text() or not self.ui.inputLs.text() or not self.ui.inputL.text() or not self.ui.inputEo.text() or not self.ui.inputLp.text() or not self.ui.inputEs.text() or not self.ui.inputEr.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            return
        
        if float(self.ui.inputHt.text()) == 0.0 or float(self.ui.inputLs.text()) == 0.0 or float(self.ui.inputL.text()) == 0.0 or float(self.ui.inputEo.text()) == 0.0 or float(self.ui.inputLp.text()) == 0.0 or float(self.ui.inputEs.text()) == 0.0 or float(self.ui.inputEr.text()) == 0.0 :
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            return
        
        if self.is_new_project:
            self.state.update("Géométrie",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()

    def go_previous(self):
        if self.is_new_project:
            self.state.update("Géométrie",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
        self.manager.previous()
    
    def closeEvent(self,event):
        if not self.ui.inputHt.text() or not self.ui.inputLs.text() or not self.ui.inputL.text() or not self.ui.inputEo.text() or not self.ui.inputLp.text() or not self.ui.inputEs.text() or not self.ui.inputEr.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
            event.ignore()
            return
        
        if float(self.ui.inputHt.text()) == 0.0 or float(self.ui.inputLs.text()) == 0.0 or float(self.ui.inputL.text()) == 0.0 or float(self.ui.inputEo.text()) == 0.0 or float(self.ui.inputLp.text()) == 0.0 or float(self.ui.inputEs.text()) == 0.0 or float(self.ui.inputEr.text()) == 0.0 :
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            event.ignore()
            return

        if self.is_new_project:
            self.state.update("Géométrie",self.results())
            self.accept()
            self.manager.next()
        else:
            self.restart_calcul_aciers()
            event.accept()
        
    def on_radio_selected(self):
        radio = self.sender()
        if radio.isChecked():
            self.accept()
            self.callback(radio.text())
    
    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.boutonTerminer.setEnabled(False)
        else:
            self.ui.boutonTerminer.setEnabled(True)
            self.ui.boutonTerminer.setDefault(True)
    
    def restart_calcul_aciers(self):
        if float(self.ui.inputL.text()) != self.state.data["Géométrie"].get("longueur_mur") \
            or float(self.ui.inputHt.text()) != self.state.data["Géométrie"].get("hauteur_mur") \
            or float(self.ui.inputLt.text()) != self.state.data["Géométrie"].get("largeur_talon") \
            or float(self.ui.inputEo.text()) != self.state.data["Géométrie"].get("epaisseur_superieure_voile") \
            or float(self.ui.inputEr.text()) != self.state.data["Géométrie"].get("epaisseur_inferieure_voile") \
            or float(self.ui.inputEs.text()) != self.state.data["Géométrie"].get("epaisseur_semelle") \
            or 'Mur poids' != self.state.data["Géométrie"].get("type_mur") \
            or float(self.ui.inputLs.text()) != self.state.data["Géométrie"].get("largeur_semelle") : 
                self.state.update("Géométrie",self.results())
                QTimer.singleShot(1000, self.manager.parent.calcul_aciers) 
        else: 
            self.state.update("Géométrie",self.results())
        

    
