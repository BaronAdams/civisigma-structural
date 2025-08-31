from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, Qt
import math
import sys
from pathlib import Path
current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent))
from artworks.ui.dalle_pleine.generated.geo_panneau_continu import Ui_Dialog
sys.path.append(str(current_dir.parent.parent.parent))
from artworks.utils.validators import float_validator

class GeoPanneauContinuDialog(QDialog):
    def __init__(self, state, callback, is_new_project, manager):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setFixedSize(574, 414)
        self.ui.boutonSuivant.setDefault(True)
        
        self.state = state
        self.callback = callback
        self.is_new_project = is_new_project
        self.manager = manager
        
        self.ui.comboBoxA2x.setEnabled(False)
        self.ui.comboBoxA2y.setEnabled(False)
        
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.enable_disable_end_button()
        self.init_validators()
        self.connect_slots()
    
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/icon-geometrie-dalle.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Géométrie du pannneau de dalle (continu)")
    
    def init_from_state(self):
        if self.state.data["Géométrie"].get("longueur_petite_portee"):
            self.ui.inputLx.setText(str(self.state.data["Géométrie"].get("longueur_petite_portee")))
        
        if self.state.data["Géométrie"].get("longueur_grande_portee"):
            self.ui.inputLy.setText(str(self.state.data["Géométrie"].get("longueur_grande_portee")))
            
        if self.state.data["Géométrie"].get("nature_appui_A1x"):
            self.ui.comboBoxA1x.setCurrentText(self.state.data["Géométrie"].get("nature_appui_A1x"))
            self.enable_disable_A2x(self.state.data["Géométrie"].get("nature_appui_A1x"))
            
        if self.state.data["Géométrie"].get("nature_appui_A2x"):
            self.ui.comboBoxA2x.setCurrentText(self.state.data["Géométrie"].get("nature_appui_A2x"))
            self.enable_disable_A1x(self.state.data["Géométrie"].get("nature_appui_A2x"))
            
        if self.state.data["Géométrie"].get("nature_appui_A1y"):
            self.ui.comboBoxA1y.setCurrentText(self.state.data["Géométrie"].get("nature_appui_A1y"))
            self.enable_disable_A2y(self.state.data["Géométrie"].get("nature_appui_A1y"))
            
        if self.state.data["Géométrie"].get("nature_appui_A2y"):
            self.ui.comboBoxA2y.setCurrentText(self.state.data["Géométrie"].get("nature_appui_A2y"))
            self.enable_disable_A1y(self.state.data["Géométrie"].get("nature_appui_A2y"))
            
        if self.state.data["Géométrie"].get("epaisseur_dalle"):
            self.ui.input_e.setText(str(self.state.data["Géométrie"].get("epaisseur_dalle")))
            
        if self.state.data["Géométrie"].get("predimensionnement_epaisseur_dalle"):
            self.ui.checkBoxPredimensionnement.setCheckState(Qt.CheckState.Checked)
            self.ui.input_e.setReadOnly(True)
            self.ui.input_e.setStyleSheet(u"background: #d0d0d0;")
            

    def init_validators(self):
        self.ui.inputLx.setValidator(float_validator)
        self.ui.inputLy.setValidator(float_validator)
        self.ui.input_e.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.checkBoxPredimensionnement.checkStateChanged.connect(self.predimensionner)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.comboBoxNaturePanneau.currentTextChanged.connect(self.change_type)
        self.ui.comboBoxA1x.currentTextChanged.connect(self.enable_disable_A2x)
        self.ui.comboBoxA2x.currentTextChanged.connect(self.enable_disable_A1x)
        self.ui.comboBoxA1y.currentTextChanged.connect(self.enable_disable_A2y)
        self.ui.comboBoxA2y.currentTextChanged.connect(self.enable_disable_A1y)
        
    def predimensionner(self,state):
        if state == Qt.CheckState.Checked:
            if not self.ui.inputLx.text() or float(self.ui.inputLx.text()) == 0.0 or not self.ui.inputLy.text() or float(self.ui.inputLy.text()) == 0.0  :
                QMessageBox.warning(self, "Informations manquantes", "Pour prédimensionner l'épaisseur, veuillez préciser correctement les dimensions du panneau de dalle")
                self.ui.checkBoxPredimensionnement.setCheckState(Qt.CheckState.Unchecked)
                return
            
            else:
                self.ui.input_e.setReadOnly(True)
                self.ui.input_e.setStyleSheet(u"background: #d0d0d0;")
                lx = float(self.ui.inputLx.text())
                ly = float(self.ui.inputLy.text())
                r= lx/ly 
                if r < 0.4 :
                    h = math.ceil(100 * lx/25)
                else:
                    h = math.ceil(100 * lx/40) 
                
                e = self.correct_thicknesses(h)
                self.ui.input_e.setText(str(e))
                
        elif state == Qt.CheckState.Unchecked:
            self.ui.input_e.setReadOnly(False)
            self.ui.input_e.setStyleSheet(u"background: #ffffff;")
            
    def correct_thicknesses(self,e):
        val = e
        while 1:
            if val%2 == 0 or val%5 == 0:
                break
            else:
                val = val + 1
                
        return round(val*0.01,2)
  
    def enable_disable_A1x(self,text):
        if text == "Appui de rive":
            self.ui.comboBoxA1x.setCurrentText("Appui intermédiaire")
            self.ui.comboBoxA1x.setEnabled(False)
        else:
            self.ui.comboBoxA1x.setEnabled(True)   
    
    def enable_disable_A2x(self,text):        
        if text == "Appui de rive":
            self.ui.comboBoxA2x.setCurrentText("Appui intermédiaire")
            self.ui.comboBoxA2x.setEnabled(False)
        else:
            self.ui.comboBoxA2x.setEnabled(True)
            
    def enable_disable_A1y(self,text):
        if text == "Appui de rive":
            self.ui.comboBoxA1y.setCurrentText("Appui intermédiaire")
            self.ui.comboBoxA1y.setEnabled(False)
        else:
            self.ui.comboBoxA1x.setEnabled(True)   
    
    def enable_disable_A2y(self,text):        
        if text == "Appui de rive":
            self.ui.comboBoxA2y.setCurrentText("Appui intermédiaire")
            self.ui.comboBoxA2y.setEnabled(False)
        else:
            self.ui.comboBoxA2y.setEnabled(True)
                  
    def results(self):
        return {
            "type_panneau":"Isolé",
            "epaisseur_dalle":float(self.ui.input_e.text()),
            "longueur_petite_portee":float(self.ui.inputLx.text()),
            "longueur_grande_portee":float(self.ui.inputLy.text()),
            "predimensionnement_epaisseur_dalle":True if self.ui.checkBoxPredimensionnement.checkState() == Qt.CheckState.Checked else False,
            "nature_appui_A1x": self.ui.comboBoxA1x.currentText(),
            "nature_appui_A2x": self.ui.comboBoxA2x.currentText(),
            "nature_appui_A1y": self.ui.comboBoxA1y.currentText(),
            "nature_appui_A2y": self.ui.comboBoxA2y.currentText()
        }
            
    def validate(self):
        if not self.ui.inputLx.text() or not self.ui.inputLy.text() or not self.ui.input_e.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs !")
            return
        
        if float(self.ui.inputLx.text()) == 0.0 or float(self.ui.inputLy.text()) == 0.0 or float(self.ui.input_e.text()) == 0.0:
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            return
        
        self.state.update("Géométrie",self.results())
        self.accept()
        self.manager.next()

    def end_validate(self):
        if not self.ui.inputLx.text() or not self.ui.inputLy.text() or not self.ui.input_e.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs !")
            return
        
        if float(self.ui.inputLx.text()) == 0.0 or float(self.ui.inputLy.text()) == 0.0 or float(self.ui.input_e.text()) == 0.0:
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            return
        
        self.state.update("Géométrie",self.results())
        self.accept()

    def go_previous(self):
        self.state.update("Géométrie",self.results())
        self.accept()
        self.manager.previous()
    
    def closeEvent(self,event):
        if not self.ui.inputLx.text() or not self.ui.inputLy.text() or not self.ui.input_e.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs !")
            event.ignore()
            return
        
        if float(self.ui.inputLx.text()) == 0.0 or float(self.ui.inputLy.text()) == 0.0 or float(self.ui.input_e.text()) == 0.0:
            QMessageBox.warning(self, "Erreur d'assignation", "Aucune des valeurs des champs ne doit être nulle! Veuillez donner des valeurs non nulles aux champs dont vous avez mis une valeur nulle")
            event.ignore()
            return

        self.state.update("Géométrie",self.results())
        if self.is_new_project:
            self.accept()
            self.manager.next()
        else:
            event.accept()
        
    def change_type(self, text):
        if text != self.state.data["Géométrie"].get("nature_panneau"):
            self.accept()
            self.callback(text)
    
    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.boutonTerminer.setEnabled(False)
        else:
            self.ui.boutonTerminer.setEnabled(True)
            self.ui.boutonTerminer.setDefault(True)
        