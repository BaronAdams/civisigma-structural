from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox, QDoubleSpinBox
import sys
import math
from pathlib import Path

# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.views.soils_table import SoilsDialog
from artworks.ui.dalots.generated.terrains import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.utils.validators import float_validator
from artworks.data.constants import *
from artworks.utils.maths import *
from artworks.state.main import dalot_default_state

class TerrainsDialog(QDialog):
    def __init__(self, manager=None,state=dalot_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.boutonSuivant.setDefault(True)
        
        self.state = state
        self.is_new_project = is_new_project
        self.manager = manager
        self.selected_remblai_soil = None
        self.selected_fondation_soil = None
        self.current_remblai_name = None
        self.current_fondation_name = None
        
        self.setFixedSize(768, 521)
        
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.enable_disable_end_button()
        self.init_validators()
        self.connect_slots()
        
    def init_from_state(self):
        soil_fondation = self.state.data["Terrains"].get("type_sol_fondation","Fondation personnalisée").strip()
        soil_remblai = self.state.data["Terrains"].get("type_sol_remblai","Remblai personnalisé").strip()
        # cond_drainage_remblai = 
        
        self.ui.comboBoxTypeSolRemblai.setCurrentText(soil_remblai)
        self.ui.comboBoxTypeSolFondation.setCurrentText(soil_fondation)
        
        if self.state.data["Terrains"].get("cohesion_effective_remblai") != None:
            self.ui.spinBoxCohesionEffRemblai.setValue(self.state.data["Terrains"].get("cohesion_effective_remblai"))
            
        if self.state.data["Terrains"].get("cohesion_effective_fondation") != None:
            self.ui.spinBoxCohesionEffFondation.setValue(self.state.data["Terrains"].get("cohesion_effective_fondation"))
        
        if self.state.data["Terrains"].get("cohesion_totale_remblai") != None:
            self.ui.spinBoxCohesionTotRemblai.setValue(self.state.data["Terrains"].get("cohesion_totale_remblai"))
            
        if self.state.data["Terrains"].get("cohesion_totale_fondation") != None:
            self.ui.spinBoxCohesionTotFondation.setValue(self.state.data["Terrains"].get("cohesion_totale_fondation"))
            
        if self.state.data["Terrains"].get("angle_frottement_remblai") != None:
            self.ui.spinBoxAngleFrottementRemblai.setValue(self.state.data["Terrains"].get("angle_frottement_remblai"))
            
        if self.state.data["Terrains"].get("angle_frottement_fondation") != None:
            self.ui.spinBoxAngleFrottementFondation.setValue(self.state.data["Terrains"].get("angle_frottement_fondation"))
        
        if self.state.data["Terrains"].get("poids_volumique_remblai") != None:
            self.ui.spinBoxPoidsVolRemblai.setValue(self.state.data["Terrains"].get("poids_volumique_remblai"))
            
        if self.state.data["Terrains"].get("poids_volumique_fondation") != None:
            self.ui.spinBoxPoidsVolFondation.setValue(self.state.data["Terrains"].get("poids_volumique_fondation"))
            
        if self.state.data["Terrains"].get("conditions_drainage_remblai") != None:
            self.ui.comboBoxConditionDrainageRemblai.setCurrentText(self.state.data["Terrains"].get("conditions_drainage_remblai"))
            if soil_remblai != "Remblai personnalisé" and soils[soil_remblai]["cond_drainage"] != "Les deux":
                self.ui.comboBoxConditionDrainageRemblai.setEnabled(False)
            
        if self.state.data["Terrains"].get("conditions_drainage_fondation") != None:
            self.ui.comboBoxConditionDrainageFondation.setCurrentText(self.state.data["Terrains"].get("conditions_drainage_fondation"))
            if soil_fondation != "Fondation personnalisée" and soils[soil_fondation]["cond_drainage"] != "Les deux":
                self.ui.comboBoxConditionDrainageFondation.setEnabled(False)
                
        if self.state.data["Terrains"].get("contrainte_admissible_fondation") != None:
            self.ui.inputContrainteAdmFondation.setText(str(self.state.data["Terrains"].get("contrainte_admissible_fondation")))
            
        if self.state.data["Terrains"].get("coef_frottement_admissible_fondation",0.00) != None:
            self.ui.inputCoefFrottementAdmFondation.setText(str(self.state.data["Terrains"].get("coef_frottement_admissible_fondation",0.00)))
            
        if self.state.data["Terrains"].get("module_pseudo_elasticite_fondation") != None:
            self.ui.inputEsolFondation.setText(str(self.state.data["Terrains"].get("module_pseudo_elasticite_fondation")))
        
        if soil_remblai != "Remblai personnalisé":
            self.ui.comboBoxTypeSolRemblai.insertItem(1, soil_remblai)
            self.ui.comboBoxTypeSolRemblai.setCurrentIndex(1)
            self.ui.spinBoxCohesionEffRemblai.lineEdit().setReadOnly(True)
            self.ui.spinBoxCohesionTotRemblai.lineEdit().setReadOnly(True)
            self.ui.spinBoxAngleFrottementRemblai.lineEdit().setReadOnly(True)
            self.ui.spinBoxPoidsVolRemblai.lineEdit().setReadOnly(True)
            self.ui.spinBoxCohesionEffRemblai.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxCohesionTotRemblai.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxAngleFrottementRemblai.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxPoidsVolRemblai.setStyleSheet("background-color: #d0d0d0;")
            
            c_remblai = soils[soil_remblai]["c'"]
            cu_remblai = soils[soil_remblai]["cu"]
            phi_remblai = soils[soil_remblai]["phi"]
            gamma_remblai = soils[soil_remblai]["gamma"]
            
            if isinstance(c_remblai,str):
                if "-" in c_remblai:
                    min_val, max_val = parse_interval(c_remblai)
                    self.ui.spinBoxCohesionEffRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxCohesionEffRemblai.setMinimum(min_val)
                    self.ui.spinBoxCohesionEffRemblai.setMaximum(max_val)
                elif c_remblai:
                    self.ui.spinBoxCohesionEffRemblai.setRange(float(c_remblai), float(c_remblai))
                    self.ui.spinBoxCohesionEffRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            else:
                self.ui.spinBoxCohesionEffRemblai.setRange(c_remblai, c_remblai)
                self.ui.spinBoxCohesionEffRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            
            if isinstance(cu_remblai,str):    
                if "-" in cu_remblai:
                    min_val, max_val = parse_interval(cu_remblai)
                    if min_val and max_val:
                        self.ui.spinBoxCohesionTotRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                        self.ui.spinBoxCohesionTotRemblai.setMinimum(min_val)
                    elif min_val and not max_val:
                        self.ui.spinBoxCohesionTotRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                        self.ui.spinBoxCohesionTotRemblai.setMinimum(min_val)
                        self.ui.spinBoxCohesionTotRemblai.setMaximum(1e10)
                    elif not min_val and not max_val:
                        self.ui.spinBoxCohesionTotRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
                        self.ui.spinBoxCohesionTotRemblai.setMinimum(0.00)
                        self.ui.spinBoxCohesionTotRemblai.setValue(0.00) 
                        self.ui.spinBoxCohesionTotRemblai.setSpecialValueText("-")    
            # elif cu_remblai:
            #         self.ui.spinBoxCohesionTotRemblai.setSpecialValueText("-")    
            #         self.ui.spinBoxCohesionTotRemblai.setRange(float(cu_remblai), float(cu_remblai))
            #         self.ui.spinBoxCohesionTotRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            
            if isinstance(phi_remblai,str):         
                if "-" in phi_remblai:
                    min_val, max_val = parse_interval(phi_remblai)
                    self.ui.spinBoxAngleFrottementRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxAngleFrottementRemblai.setMinimum(min_val)
                    self.ui.spinBoxAngleFrottementRemblai.setMaximum(max_val)
                elif phi_remblai:
                    self.ui.spinBoxAngleFrottementRemblai.setRange(float(phi_remblai), float(phi_remblai))
                    self.ui.spinBoxAngleFrottementRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            else:
                self.ui.spinBoxAngleFrottementRemblai.setRange(phi_remblai, phi_remblai)
                self.ui.spinBoxAngleFrottementRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            
            if isinstance(gamma_remblai,str):    
                if "-" in gamma_remblai:
                    min_val, max_val = parse_interval(gamma_remblai)
                    self.ui.spinBoxPoidsVolRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxPoidsVolRemblai.setMinimum(min_val)
                    self.ui.spinBoxPoidsVolRemblai.setMaximum(max_val)
                elif gamma_remblai:
                    self.ui.spinBoxPoidsVolRemblai.setRange(float(gamma_remblai), float(gamma_remblai))
                    self.ui.spinBoxPoidsVolRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            else:
                self.ui.spinBoxPoidsVolRemblai.setRange(gamma_remblai, gamma_remblai)
                self.ui.spinBoxPoidsVolRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        else:
            self.ui.spinBoxCohesionEffRemblai.lineEdit().setReadOnly(False)
            self.ui.spinBoxCohesionTotRemblai.lineEdit().setReadOnly(False)
            self.ui.spinBoxAngleFrottementRemblai.lineEdit().setReadOnly(False)
            self.ui.spinBoxPoidsVolRemblai.lineEdit().setReadOnly(False)
            self.ui.spinBoxCohesionEffRemblai.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxCohesionTotRemblai.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxAngleFrottementRemblai.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxPoidsVolRemblai.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxCohesionTotRemblai.setSpecialValueText("-")
        
        if soil_fondation != "Fondation personnalisée":
            self.ui.comboBoxTypeSolFondation.insertItem(1, soil_fondation)
            self.ui.comboBoxTypeSolFondation.setCurrentIndex(1)
            self.ui.spinBoxCohesionEffFondation.lineEdit().setReadOnly(True)
            self.ui.spinBoxCohesionTotFondation.lineEdit().setReadOnly(True)
            self.ui.spinBoxAngleFrottementFondation.lineEdit().setReadOnly(True)
            self.ui.spinBoxPoidsVolFondation.lineEdit().setReadOnly(True)
            self.ui.inputContrainteAdmFondation.setReadOnly(True)
            self.ui.inputCoefFrottementAdmFondation.setReadOnly(True)
            self.ui.inputEsolFondation.setReadOnly(True)
            self.ui.spinBoxCohesionEffFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxCohesionTotFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxAngleFrottementFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxPoidsVolFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.inputContrainteAdmFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.inputCoefFrottementAdmFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.inputEsolFondation.setStyleSheet("background-color: #d0d0d0;")
            
            c_fondation = soils[soil_fondation]["c'"]
            cu_fondation = soils[soil_fondation]["cu"]
            phi_fondation = soils[soil_fondation]["phi"]
            gamma_fondation = soils[soil_fondation]["gamma"]
            Esol_fondation = soils[soil_fondation]["Esol"]
            PRE_UT_fondation = soils[soil_fondation]["PRE_UT"]
            
            if isinstance(c_fondation,str):
                if "-" in c_fondation:
                    min_val, max_val = parse_interval(c_fondation)
                    self.ui.spinBoxCohesionEffFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxCohesionEffFondation.setMinimum(min_val)
                    self.ui.spinBoxCohesionEffFondation.setMaximum(max_val)
                elif c_fondation:
                    self.ui.spinBoxCohesionEffFondation.setRange(float(c_fondation), float(c_fondation))
                    self.ui.spinBoxCohesionEffFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            else:
                self.ui.spinBoxCohesionEffFondation.setRange(c_fondation, c_fondation)
                self.ui.spinBoxCohesionEffFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            
            if isinstance(cu_fondation,str):        
                if "-" in cu_fondation:
                    min_val, max_val = parse_interval(cu_fondation)
                    if min_val and max_val:
                        self.ui.spinBoxCohesionTotFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                        self.ui.spinBoxCohesionTotFondation.setRange(min_val,max_val)
                        self.ui.spinBoxCohesionTotFondation.setValue(min_val)
                    elif min_val and not max_val:
                        self.ui.spinBoxCohesionTotFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                        self.ui.spinBoxCohesionTotFondation.setRange(min_val,1e10)
                        self.ui.spinBoxCohesionTotFondation.setValue(min_val)
                    elif not min_val and not max_val:
                        self.ui.spinBoxCohesionTotFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
                        self.ui.spinBoxCohesionTotFondation.setRange(0,0)     
                        self.ui.spinBoxCohesionTotFondation.setValue(0.00)     
                elif cu_fondation:
                        self.ui.spinBoxCohesionTotFondation.setRange(cu_fondation, cu_fondation)
                        self.ui.spinBoxCohesionTotFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            
            if isinstance(phi_fondation,str):        
                if "-" in phi_fondation:
                    min_val, max_val = parse_interval(phi_fondation)
                    self.ui.spinBoxAngleFrottementFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxAngleFrottementFondation.setRange(min_val,max_val)
                    self.ui.spinBoxAngleFrottementFondation.setValue(min_val)
                elif phi_fondation:
                    self.ui.spinBoxAngleFrottementFondation.setRange(float(phi_fondation), float(phi_fondation))
                    self.ui.spinBoxAngleFrottementFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            else:
                self.ui.spinBoxAngleFrottementFondation.setRange(float(phi_fondation), float(phi_fondation))
                self.ui.spinBoxAngleFrottementFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            
            if isinstance(gamma_fondation,str):     
                if "-" in gamma_fondation:
                    min_val, max_val = parse_interval(gamma_fondation)
                    self.ui.spinBoxPoidsVolFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxPoidsVolFondation.setMinimum(min_val)
                    self.ui.spinBoxPoidsVolFondation.setMaximum(max_val)
                elif gamma_fondation:
                    self.ui.spinBoxPoidsVolFondation.setRange(float(gamma_fondation), float(gamma_fondation))
                    self.ui.spinBoxPoidsVolFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            else:
                self.ui.spinBoxPoidsVolFondation.setRange(gamma_fondation, gamma_fondation)
                self.ui.spinBoxPoidsVolFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            
            if PRE_UT_fondation:
                min_val, max_val = parse_interval(PRE_UT_fondation)
                self.ui.inputContrainteAdmFondation.setText(str(float(min_val)))     
        else:
            self.ui.spinBoxCohesionEffFondation.lineEdit().setReadOnly(False)
            self.ui.spinBoxCohesionTotFondation.lineEdit().setReadOnly(False)
            self.ui.spinBoxAngleFrottementFondation.lineEdit().setReadOnly(False)
            self.ui.spinBoxPoidsVolFondation.lineEdit().setReadOnly(False)
            self.ui.inputContrainteAdmFondation.setReadOnly(False)
            self.ui.inputCoefFrottementAdmFondation.setReadOnly(False)
            self.ui.inputEsolFondation.setReadOnly(False)
            self.ui.spinBoxCohesionEffFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxCohesionTotFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxAngleFrottementFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxPoidsVolFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.inputContrainteAdmFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.inputEsolFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxCohesionTotFondation.setSpecialValueText("-")
        
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/icon-terrain.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Terrains")
        
    def init_validators(self):
        self.ui.inputCoefFrottementAdmFondation.setValidator(float_validator)
        self.ui.inputContrainteAdmFondation.setValidator(float_validator)
        self.ui.inputEsolFondation.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
        self.ui.comboBoxTypeSolRemblai.currentTextChanged.connect(self.on_combo_remblai_changed)
        self.ui.comboBoxTypeSolFondation.currentTextChanged.connect(self.on_combo_fondation_changed)
        self.ui.spinBoxAngleFrottementFondation.valueChanged.connect(self.update_coef_frot_adm_by_angle)
        self.ui.spinBoxCohesionEffFondation.valueChanged.connect(self.update_coef_frot_adm_by_cohesion)
        
    def on_combo_remblai_changed(self, text):
        if text == "* Choisir un type de sol":
            dialog = SoilsDialog(self)
            if dialog.exec():
                self.selected_remblai_soil = dialog.get_selected_soil()
            
            if dialog.get_selected_soil():
                sol_name = self.selected_remblai_soil[0].strip()
                if self.ui.comboBoxTypeSolRemblai.count() == 3:
                    self.ui.comboBoxTypeSolRemblai.removeItem(1)
                self.ui.comboBoxTypeSolRemblai.insertItem(1, sol_name)
                self.ui.comboBoxTypeSolRemblai.setCurrentIndex(1)
                self.create_remblai_parameter_widgets(self.selected_remblai_soil)
            else:
                values = [self.ui.comboBoxTypeSolRemblai.itemText(i) for i in range(self.ui.comboBoxTypeSolRemblai.count())]
                if self.current_remblai_name:
                    self.ui.comboBoxTypeSolRemblai.setCurrentIndex(values.index(self.current_remblai_name))
                else:
                    if self.ui.comboBoxTypeSolRemblai.count() == 3:
                        self.ui.comboBoxTypeSolRemblai.setCurrentIndex(1)
                    else:
                        self.ui.comboBoxTypeSolRemblai.setCurrentIndex(0)
        elif text == "Remblai personnalisé":
            self.create_remblai_parameter_widgets(None)
            self.current_remblai_name = "Remblai personnalisé"
        else:
            self.create_remblai_parameter_widgets(self.selected_remblai_soil)
            self.current_remblai_name = self.selected_remblai_soil[0].strip()
        # print(self.current_remblai_name)
            
    def on_combo_fondation_changed(self, text):
        if text == "* Choisir un type de sol":
            dialog = SoilsDialog(self)
            if dialog.exec():
                self.selected_fondation_soil = dialog.get_selected_soil()
                
            if dialog.get_selected_soil():
                sol_name = self.selected_fondation_soil[0].strip()
                if self.ui.comboBoxTypeSolFondation.count() == 3:
                    self.ui.comboBoxTypeSolFondation.removeItem(1)
                self.ui.comboBoxTypeSolFondation.insertItem(1, sol_name)
                self.ui.comboBoxTypeSolFondation.setCurrentIndex(1)
                self.create_fondation_parameter_widgets(self.selected_fondation_soil)
            else:
                values = [self.ui.comboBoxTypeSolFondation.itemText(i) for i in range(self.ui.comboBoxTypeSolFondation.count())]
                if self.current_fondation_name:
                    self.ui.comboBoxTypeSolFondation.setCurrentIndex(values.index(self.current_fondation_name))
                else:
                    if self.ui.comboBoxTypeSolFondation.count() == 3:
                        self.ui.comboBoxTypeSolFondation.setCurrentIndex(1)
                    else:
                        self.ui.comboBoxTypeSolFondation.setCurrentIndex(0)
                        
        elif text == "Fondation personnalisée":
            self.current_fondation_name = text
            self.create_fondation_parameter_widgets(None)
        else:
            self.current_fondation_name = self.selected_fondation_soil[0].strip()
            self.create_fondation_parameter_widgets(self.selected_fondation_soil)
    
    def create_remblai_parameter_widgets(self, sol_data):
        if sol_data:
            soil_name = sol_data[0].strip()
            c_text,cu_text, phi_text, gamma_text = sol_data[1:5]  # valeurs
            values = [c_text,cu_text, phi_text, gamma_text]
            self.ui.spinBoxCohesionEffRemblai.lineEdit().setReadOnly(True)
            self.ui.spinBoxCohesionTotRemblai.lineEdit().setReadOnly(True)
            self.ui.spinBoxAngleFrottementRemblai.lineEdit().setReadOnly(True)
            self.ui.spinBoxPoidsVolRemblai.lineEdit().setReadOnly(True)
            self.ui.spinBoxCohesionEffRemblai.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxCohesionTotRemblai.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxAngleFrottementRemblai.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxPoidsVolRemblai.setStyleSheet("background-color: #d0d0d0;")
        else:
            soil_name = self.ui.comboBoxTypeSolRemblai.currentText().strip()
            values = [self.ui.spinBoxCohesionEffRemblai.value(), 
                      self.ui.spinBoxCohesionTotRemblai.value(), 
                      self.ui.spinBoxAngleFrottementRemblai.value(),
                      self.ui.spinBoxPoidsVolRemblai.value()
            ]
            self.ui.spinBoxCohesionEffRemblai.lineEdit().setReadOnly(False)
            self.ui.spinBoxCohesionTotRemblai.lineEdit().setReadOnly(False)
            self.ui.spinBoxAngleFrottementRemblai.lineEdit().setReadOnly(False)
            self.ui.spinBoxPoidsVolRemblai.lineEdit().setReadOnly(False)
            self.ui.spinBoxCohesionEffRemblai.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxCohesionTotRemblai.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxAngleFrottementRemblai.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxPoidsVolRemblai.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxCohesionTotRemblai.setSpecialValueText("-")

        if isinstance(values[0],str):
            if "-" in values[0]:
                min_val, max_val = parse_interval(values[0])
                self.ui.spinBoxCohesionEffRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                self.ui.spinBoxCohesionEffRemblai.setMinimum(min_val)
                self.ui.spinBoxCohesionEffRemblai.setMaximum(max_val)
                self.ui.spinBoxCohesionEffRemblai.setValue(min_val)
            elif values[0]:
                self.ui.spinBoxCohesionEffRemblai.setRange(float(values[0]), float(values[0]))
                self.ui.spinBoxCohesionEffRemblai.setValue(float(values[0]))
                self.ui.spinBoxCohesionEffRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        elif isinstance(values[0],float):
            self.ui.spinBoxCohesionEffRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            self.ui.spinBoxCohesionEffRemblai.setValue(float(values[0]))
            self.ui.spinBoxCohesionEffRemblai.setMinimum(0)
            self.ui.spinBoxCohesionEffRemblai.setMaximum(1e10)
        
        if isinstance(values[1],str):         
            if "-" in values[1]:
                min_val, max_val = parse_interval(values[1])
                if min_val and max_val:
                    self.ui.spinBoxCohesionTotRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxCohesionTotRemblai.setRange(min_val,max_val)
                    self.ui.spinBoxCohesionTotRemblai.setValue(min_val)
                    self.ui.spinBoxCohesionTotRemblai.setSpecialValueText("")    
                elif min_val and not max_val:
                    self.ui.spinBoxCohesionTotRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxCohesionTotRemblai.setRange(min_val,1e10)
                    self.ui.spinBoxCohesionTotRemblai.setValue(min_val)
                    self.ui.spinBoxCohesionTotRemblai.setSpecialValueText("")    
                elif not min_val and not max_val:
                    self.ui.spinBoxCohesionTotRemblai.setRange(0,0)
                    self.ui.spinBoxCohesionTotRemblai.setValue(0.00) 
                    self.ui.spinBoxCohesionTotRemblai.setSpecialValueText("-")
                    self.ui.spinBoxCohesionTotRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        elif isinstance(values[1],float):
            self.ui.spinBoxCohesionTotRemblai.setRange(0,1e10)    
            self.ui.spinBoxCohesionTotRemblai.setValue(float(values[1]))
            self.ui.spinBoxCohesionTotRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)

        if isinstance(values[2],str):
            if "-" in values[2]:
                min_val, max_val = parse_interval(values[2])
                self.ui.spinBoxAngleFrottementRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                self.ui.spinBoxAngleFrottementRemblai.setMinimum(min_val)
                self.ui.spinBoxAngleFrottementRemblai.setMaximum(max_val)
                self.ui.spinBoxAngleFrottementRemblai.setValue(min_val)
            elif values[2]:
                self.ui.spinBoxAngleFrottementRemblai.setRange(float(values[2]), float(values[2]))
                self.ui.spinBoxAngleFrottementRemblai.setValue(float(values[2]))
                self.ui.spinBoxAngleFrottementRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        
        elif isinstance(values[2],float):
            self.ui.spinBoxAngleFrottementRemblai.setRange(0,1e10) 
            self.ui.spinBoxAngleFrottementRemblai.setValue(values[2])
            self.ui.spinBoxAngleFrottementRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
            
        
        if isinstance(values[3],str):    
            if "-" in values[3]:
                min_val, max_val = parse_interval(values[3])
                self.ui.spinBoxPoidsVolRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                self.ui.spinBoxPoidsVolRemblai.setMinimum(min_val)
                self.ui.spinBoxPoidsVolRemblai.setMaximum(max_val)
                self.ui.spinBoxPoidsVolRemblai.setValue(min_val)
            elif values[3]:
                self.ui.spinBoxPoidsVolRemblai.setRange(float(values[3]), float(values[3]))
                self.ui.spinBoxPoidsVolRemblai.setValue(float(values[3]))
                self.ui.spinBoxPoidsVolRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        
        elif isinstance(values[3],float):
            self.ui.spinBoxPoidsVolRemblai.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
            self.ui.spinBoxPoidsVolRemblai.setMinimum(0)
            self.ui.spinBoxPoidsVolRemblai.setMaximum(1e10)
            self.ui.spinBoxPoidsVolRemblai.setValue(values[3])
        
        if soil_name != "Remblai personnalisé":
            cond_drainage = soils[soil_name]["cond_drainage"]
            self.ui.comboBoxConditionDrainageRemblai.setCurrentText(cond_drainage)
            if cond_drainage != "Les deux":
                self.ui.comboBoxConditionDrainageRemblai.setEnabled(False)
            else:
                self.ui.comboBoxConditionDrainageRemblai.setEnabled(True)
        else:
            self.ui.comboBoxConditionDrainageRemblai.setEnabled(True)
                
    
    def create_fondation_parameter_widgets(self, sol_data):
        if sol_data:
            soil_name = sol_data[0].strip()
            c_text,cu_text, phi_text, gamma_text,esol_text, preut_text = sol_data[1:7]  # valeurs
            values = [c_text, cu_text, phi_text, gamma_text, esol_text, preut_text]
            self.ui.spinBoxCohesionEffFondation.lineEdit().setReadOnly(True)
            self.ui.spinBoxCohesionTotFondation.lineEdit().setReadOnly(True)
            self.ui.spinBoxAngleFrottementFondation.lineEdit().setReadOnly(True)
            self.ui.spinBoxPoidsVolFondation.lineEdit().setReadOnly(True)
            self.ui.inputContrainteAdmFondation.setReadOnly(True)
            self.ui.inputCoefFrottementAdmFondation.setReadOnly(True)
            self.ui.inputEsolFondation.setReadOnly(True)
            self.ui.spinBoxCohesionEffFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxCohesionTotFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxAngleFrottementFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.spinBoxPoidsVolFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.inputContrainteAdmFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.inputCoefFrottementAdmFondation.setStyleSheet("background-color: #d0d0d0;")
            self.ui.inputEsolFondation.setStyleSheet("background-color: #d0d0d0;")
        else:
            soil_name = self.ui.comboBoxTypeSolFondation.currentText().strip()
            values = [self.ui.spinBoxCohesionEffFondation.value(), 
                      self.ui.spinBoxCohesionTotFondation.value(), 
                      self.ui.spinBoxAngleFrottementFondation.value(),
                      self.ui.spinBoxPoidsVolFondation.value(),
                      float(self.ui.inputEsolFondation.text()) if self.ui.inputEsolFondation.text() else 0.00,
                      float(self.ui.inputContrainteAdmFondation.text()) if self.ui.inputContrainteAdmFondation.text() else 0.00 
            ]
            self.ui.spinBoxCohesionEffFondation.lineEdit().setReadOnly(False)
            self.ui.spinBoxCohesionTotFondation.lineEdit().setReadOnly(False)
            self.ui.spinBoxAngleFrottementFondation.lineEdit().setReadOnly(False)
            self.ui.spinBoxPoidsVolFondation.lineEdit().setReadOnly(False)
            self.ui.inputContrainteAdmFondation.setReadOnly(False)
            self.ui.inputCoefFrottementAdmFondation.setReadOnly(False)
            self.ui.inputEsolFondation.setReadOnly(False)
            self.ui.spinBoxCohesionEffFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxCohesionTotFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxAngleFrottementFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxPoidsVolFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.inputContrainteAdmFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.inputEsolFondation.setStyleSheet("background-color: #ffffff;")
            self.ui.spinBoxCohesionTotFondation.setSpecialValueText("-")

        if isinstance(values[0],str):
            if "-" in values[0]:
                min_val, max_val = parse_interval(values[0])
                self.ui.spinBoxCohesionEffFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                self.ui.spinBoxCohesionEffFondation.setMinimum(min_val)
                self.ui.spinBoxCohesionEffFondation.setMaximum(max_val)
                self.ui.spinBoxCohesionEffFondation.setValue(min_val)
            elif values[0]:
                self.ui.spinBoxCohesionEffFondation.setRange(float(values[0]), float(values[0]))
                self.ui.spinBoxCohesionEffFondation.setValue(float(values[0]))
                self.ui.spinBoxCohesionEffFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        elif isinstance(values[0],float):
            self.ui.spinBoxCohesionEffFondation.setMinimum(0)
            self.ui.spinBoxCohesionEffFondation.setMaximum(1e10)
            self.ui.spinBoxCohesionEffFondation.setValue(values[0])  
            self.ui.spinBoxCohesionEffFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        
        if isinstance(values[1],str):       
            if "-" in values[1]:
                min_val, max_val = parse_interval(values[1])
                if min_val and max_val:
                    self.ui.spinBoxCohesionTotFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxCohesionTotFondation.setRange(min_val, max_val)
                    self.ui.spinBoxCohesionTotFondation.setValue(min_val)
                    self.ui.spinBoxCohesionTotFondation.setSpecialValueText("")
                elif min_val and not max_val:
                    self.ui.spinBoxCohesionTotFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                    self.ui.spinBoxCohesionTotFondation.setRange(min_val,1e10)
                    self.ui.spinBoxCohesionTotFondation.setValue(min_val)
                    self.ui.spinBoxCohesionTotFondation.setSpecialValueText("")
                elif not min_val and not max_val:
                    self.ui.spinBoxCohesionTotFondation.setRange(0,0)     
                    self.ui.spinBoxCohesionTotFondation.setValue(0.00)     
                    self.ui.spinBoxCohesionTotFondation.setSpecialValueText("-")
                    self.ui.spinBoxCohesionTotFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
                    
        elif isinstance(values[1],float):
            self.ui.spinBoxCohesionTotFondation.setRange(0,1e10)
            self.ui.spinBoxCohesionTotFondation.setValue(values[1])
            self.ui.spinBoxCohesionTotFondation.setSpecialValueText("")
            self.ui.spinBoxCohesionTotFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
                        
        if isinstance(values[2],str):
            if "-" in values[2]:
                min_val, max_val = parse_interval(values[2])
                self.ui.spinBoxAngleFrottementFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                self.ui.spinBoxAngleFrottementFondation.setRange(min_val, max_val)
                self.ui.spinBoxAngleFrottementFondation.setValue(min_val)
            elif values[2]:
                self.ui.spinBoxAngleFrottementFondation.setRange(float(values[2]), float(values[2]))
                self.ui.spinBoxAngleFrottementFondation.setValue(float(values[2]))
                self.ui.spinBoxAngleFrottementFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        
        elif isinstance(values[2],float):    
                self.ui.spinBoxAngleFrottementFondation.setRange(0, 1e10)
                self.ui.spinBoxAngleFrottementFondation.setValue(values[2])
                self.ui.spinBoxAngleFrottementFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        
        if isinstance(values[3],str):        
            if "-" in values[3]:
                min_val, max_val = parse_interval(values[3])
                self.ui.spinBoxPoidsVolFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.UpDownArrows)
                self.ui.spinBoxPoidsVolFondation.setRange(min_val, max_val)
                self.ui.spinBoxPoidsVolFondation.setValue(min_val)
            elif values[3]:
                self.ui.spinBoxPoidsVolFondation.setRange(float(values[3]), float(values[3]))
                self.ui.spinBoxPoidsVolFondation.setValue(float(values[3]))
                self.ui.spinBoxPoidsVolFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        elif isinstance(values[3],float):
            self.ui.spinBoxPoidsVolFondation.setRange(0, 1e10)
            self.ui.spinBoxPoidsVolFondation.setValue(float(values[3]))
            self.ui.spinBoxPoidsVolFondation.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
                    
        if values[4]:
            self.ui.inputEsolFondation.setText(str(float(values[4])))
        
        if isinstance(values[5],str):
            if "-" in values[5]:
                min_val, max_val = parse_interval(values[5])
                self.ui.inputContrainteAdmFondation.setText(str(float(min_val)))  
            elif values[5]:
                self.ui.inputContrainteAdmFondation.setText(str(values[5]))
        elif isinstance(values[5],float):
                self.ui.inputContrainteAdmFondation.setText(str(values[5]))
            
        if soil_name != "Fondation personnalisée":
            cond_drainage = soils[soil_name]["cond_drainage"]
            self.ui.comboBoxConditionDrainageFondation.setCurrentText(cond_drainage)
            if cond_drainage != "Les deux":
                self.ui.comboBoxConditionDrainageFondation.setEnabled(False)
            else:
                self.ui.comboBoxConditionDrainageFondation.setEnabled(True)
        else:
            self.ui.comboBoxConditionDrainageFondation.setEnabled(True)

    def update_coef_frot_adm_by_angle(self,value):
        angle_radians = math.radians(value)
        c = self.ui.spinBoxCohesionEffFondation.value()
        val = round(math.tan(angle_radians) / 1.25, 2) if c < 10 else round(math.tan(angle_radians) / 1.4, 2)
        self.ui.inputCoefFrottementAdmFondation.setText(str(val))

        
    def update_coef_frot_adm_by_cohesion(self,value):
        angle_radians = math.radians(self.ui.spinBoxAngleFrottementFondation.value())
        val = round(math.tan(angle_radians) / 1.25, 2) if value < 10 else round(math.tan(angle_radians) / 1.4, 2)
        self.ui.inputCoefFrottementAdmFondation.setText(str(val))
            
    def results(self):
        return {
            "type_sol_remblai": self.ui.comboBoxTypeSolRemblai.currentText(),
            "type_sol_fondation": self.ui.comboBoxTypeSolFondation.currentText(),
            "cohesion_effective_remblai": self.ui.spinBoxCohesionEffRemblai.value(),
            "cohesion_effective_fondation": self.ui.spinBoxCohesionEffFondation.value(),
            "cohesion_totale_remblai": self.ui.spinBoxCohesionTotRemblai.value(),
            "cohesion_totale_fondation": self.ui.spinBoxCohesionTotFondation.value(),
            "angle_frottement_remblai": self.ui.spinBoxAngleFrottementRemblai.value(),
            "angle_frottement_fondation": self.ui.spinBoxAngleFrottementFondation.value(),
            "poids_volumique_remblai": self.ui.spinBoxPoidsVolRemblai.value(),
            "poids_volumique_fondation": self.ui.spinBoxPoidsVolFondation.value(),
            "conditions_drainage_remblai": self.ui.comboBoxConditionDrainageRemblai.currentText(),
            "conditions_drainage_fondation": self.ui.comboBoxConditionDrainageFondation.currentText(),
            "contrainte_admissible_fondation": float(self.ui.inputContrainteAdmFondation.text()) if self.ui.inputContrainteAdmFondation.text() else None,
            "coef_frottement_admissible_fondation": float(self.ui.inputCoefFrottementAdmFondation.text()) if self.ui.inputCoefFrottementAdmFondation.text() else None,
            "module_pseudo_elasticite_fondation":float(self.ui.inputEsolFondation.text()) if self.ui.inputEsolFondation.text() else None
        }
    
    def validate(self):
        if not self.ui.inputContrainteAdmFondation.text(): 
            QMessageBox.warning(self, "Informations manquantes", "Veuillez donner une valeur à la contrainte verticale admissible de fondation")
            return
        
        if not self.ui.inputEsolFondation.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez donner une valeur au module de pseudo-elasticité de fondation")
            return
        
        if self.ui.spinBoxAngleFrottementRemblai.value() == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de l'angle de frottement interne du remblai ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            return
        
        if self.ui.spinBoxAngleFrottementFondation.value() == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de l'angle de frottement interne de fondation ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            return
        
        if float(self.ui.inputContrainteAdmFondation.text()) == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de la contrainte verticale admissible de fondation ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            return
        
        if float(self.ui.inputEsolFondation.text()) < 2 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur du module de pseudo-elasticité de fondation ne peut pas être inférieure à 2MPa ! Veuillez corriger sa valeur")
            return
        self.state.update("Terrains",self.results())
        self.accept()
        self.manager.next()
    
    def end_validate(self):
        if not self.ui.inputContrainteAdmFondation.text(): 
            QMessageBox.warning(self, "Informations manquantes", "Veuillez donner une valeur à la contrainte verticale admissible de fondation")
            return
        
        if not self.ui.inputEsolFondation.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez donner une valeur au module de pseudo-elasticité de fondation")
            return
        
        if self.ui.spinBoxAngleFrottementRemblai.value() == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de l'angle de frottement interne du remblai ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            return
        
        if self.ui.spinBoxAngleFrottementFondation.value() == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de l'angle de frottement interne de fondation ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            return
        
        if float(self.ui.inputContrainteAdmFondation.text()) == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de la contrainte verticale admissible de fondation ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            return
        
        if float(self.ui.inputEsolFondation.text()) < 2 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur du module de pseudo-elasticité de fondation ne peut pas être inférieure à 2MPa ! Veuillez corriger sa valeur")
            return
        self.state.update("Terrains",self.results())
        self.accept()

    def go_previous(self):
        self.state.update("Terrains",self.results())
        self.accept()
        self.manager.previous()
    
    def closeEvent(self,event):
        if not self.ui.inputContrainteAdmFondation.text(): 
            QMessageBox.warning(self, "Informations manquantes", "Veuillez donner une valeur à la contrainte verticale admissible de fondation")
            event.ignore()
            return
        
        if not self.ui.inputEsolFondation.text() :
            QMessageBox.warning(self, "Informations manquantes", "Veuillez donner une valeur au module de pseudo-elasticité de fondation")
            event.ignore()
            return
        
        if self.ui.spinBoxAngleFrottementRemblai.value() == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de l'angle de frottement interne du remblai ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            event.ignore()
            return
        
        if self.ui.spinBoxAngleFrottementFondation.value() == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de l'angle de frottement interne de fondation ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            event.ignore()
            return
        
        if float(self.ui.inputContrainteAdmFondation.text()) == 0 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur de la contrainte verticale admissible de fondation ne peut pas être nulle! Veuillez l'assigner une valeur non nulle")
            event.ignore()
            return
        
        if float(self.ui.inputEsolFondation.text()) < 2 :
            QMessageBox.warning(self, "Erreur d'assignation", "La valeur du module de pseudo-elasticité de fondation ne peut pas être inférieure à 2MPa ! Veuillez corriger sa valeur")
            return
        
        self.state.update("Terrains",self.results())
        if self.is_new_project:
            self.accept()
            self.manager.next()
        else:
            event.accept()

    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.boutonTerminer.setEnabled(False)
        else:
            self.ui.boutonTerminer.setEnabled(True)
            self.ui.boutonTerminer.setDefault(True)
            
if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = TerrainsDialog()
    dialog.show()
    sys.exit(app.exec())
