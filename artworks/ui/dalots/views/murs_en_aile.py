from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon,Qt
from PySide6.QtCore import QSize, QTimer
from pathlib import Path
import sys
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.generated.murs_en_aile import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.utils.validators import float_validator
from artworks.utils.maths import *
from artworks.state.main import dalot_default_state

class MursEnAileDialog(QDialog):
    def __init__(self, manager=None,state=dalot_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.boutonSuivant.setDefault(True)
            
        self.state = state
        self.is_new_project = is_new_project
        self.manager = manager
        
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.enable_disable_end_button()
        self.init_validators()
        self.connect_slots()
        
    def set_dialog_title_and_icon(self):
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/cantiliver-mur-icon.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Murs en aile")
        
    def init_from_state(self):
        if self.state.data["Géométrie"].get("hauteur_ouverture",3) <= 3:
            D = 1
        else:
            D = 1.5
            
        if self.state.data["Murs en aile"].get("phi1") != None:
            self.ui.inputAngleDroitBas.setText(str(self.state.data["Murs en aile"].get("phi1")))
            
        if self.state.data["Murs en aile"].get("phi2") != None:
            self.ui.inputAngleDroitHaut.setText(str(self.state.data["Murs en aile"].get("phi2")))
            
        if self.state.data["Murs en aile"].get("phi3") != None:
            self.ui.inputAngleGaucheHaut.setText(str(self.state.data["Murs en aile"].get("phi3")))
            
        if self.state.data["Murs en aile"].get("phi4") != None:
            self.ui.inputAngleGaucheBas.setText(str(self.state.data["Murs en aile"].get("phi4")))
            
        if self.state.data["Murs en aile"].get("profondeur_mur_en_aile") != None:
            self.ui.inputProfondeurAncrage.setText(str(self.state.data["Murs en aile"].get("profondeur_mur_en_aile")))
        else:  
            self.ui.inputProfondeurAncrage.setText(str(D))
            
        if self.state.data["Murs en aile"].get("hauteur_mur_en_aile_sur_fondation") != None:
            self.ui.inputHauteurSurFondation.setText(str(self.state.data["Murs en aile"].get("hauteur_mur_en_aile_sur_fondation")))
        else:
            H_sur_fondation = self.state.data["Géométrie"].get("hauteur_ouverture",3) + self.state.data["Géométrie"].get("epaisseur_radier",0.3) + self.state.data["Géométrie"].get("epaisseur_tablier",0.3)
            self.ui.inputHauteurSurFondation.setText(str(round(H_sur_fondation,2)))
        
        if self.state.data["Murs en aile"].get("epaisseur_mur_en_aile") != None:
            self.ui.inputEpaisseurMur.setText(str(self.state.data["Murs en aile"].get("epaisseur_mur_en_aile")))
        else:
            H = round(H_sur_fondation,2) + self.state.data["Murs en aile"].get("profondeur_mur_en_aile",D)
            e_mur = max(H/12, self.state.data["Géométrie"].get("epaisseur_piedroit",0.3))
            self.ui.inputEpaisseurMur.setText(str(round(e_mur,2)))

        if self.state.data["Murs en aile"].get("avant_pied_mur_en_aile") != None:
            self.ui.inputAvantPied.setText(str(self.state.data["Murs en aile"].get("avant_pied_mur_en_aile")))

        if self.state.data["Murs en aile"].get("largeur_base_mur_en_aile") != None:
            self.ui.inputLargeurBase.setText(str(self.state.data["Murs en aile"].get("largeur_base_mur_en_aile")))
            
        if self.state.data["Murs en aile"].get("patin_semelle_mur_en_aile") != None:
            self.ui.inputPatin.setText(str(self.state.data["Murs en aile"].get("patin_semelle_mur_en_aile")))
        else:
            H = round(H_sur_fondation,2) + self.state.data["Murs en aile"].get("profondeur_mur_en_aile",D)
            self.ui.inputPatin.setText(str(custom_round_to_2_decimals(H/8)))
            
        if self.state.data["Murs en aile"].get("talon_semelle_mur_en_aile") != None:
            self.ui.inputTalon.setText(str(self.state.data["Murs en aile"].get("talon_semelle_mur_en_aile")))
        else:
            H = round(H_sur_fondation,2) + self.state.data["Murs en aile"].get("profondeur_mur_en_aile",D)
            e_mur = max(H/12, self.state.data["Géométrie"].get("epaisseur_piedroit",0.3))
            e_talon = 0.20 + 0.45 * H - self.state.data["Murs en aile"].get("patin_semelle_mur_en_aile",custom_round_to_2_decimals(H/8)) - self.state.data["Murs en aile"].get("epaisseur_mur_en_aile",e_mur) 
            self.ui.inputTalon.setText(str(round(e_talon,2)))
        
        if self.state.data["Murs en aile"].get("pas_de_murs_en_aile"):
            self.disable_or_enable_all_widgets(Qt.CheckState.Checked)
            self.ui.checkBoxSkipMursEnAile.setCheckState(Qt.CheckState.Checked)
        
    def init_validators(self):
        self.ui.inputAngleDroitBas.setValidator(float_validator)
        self.ui.inputAngleDroitHaut.setValidator(float_validator)
        self.ui.inputAngleGaucheHaut.setValidator(float_validator)
        self.ui.inputAngleGaucheBas.setValidator(float_validator)
        self.ui.inputEpaisseurMur.setValidator(float_validator)
        self.ui.inputProfondeurAncrage.setValidator(float_validator)
        self.ui.inputHauteurSurFondation.setValidator(float_validator)
        self.ui.inputAvantPied.setValidator(float_validator)
        self.ui.inputLargeurBase.setValidator(float_validator)
        self.ui.inputPatin.setValidator(float_validator)
        self.ui.inputTalon.setValidator(float_validator)
    
    def connect_slots(self):
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
        self.ui.checkBoxSkipMursEnAile.checkStateChanged.connect(self.disable_or_enable_all_widgets)
        self.ui.checkBoxPredimensionnementAngles.checkStateChanged.connect(self.predimensionner_angles)
        self.ui.checkBoxPredimensionnementMur.checkStateChanged.connect(self.predimensionner_mur)
        
    def disable_or_enable_all_widgets(self,state):
        if state == Qt.CheckState.Checked:
            self.ui.groupBoxAnglesMursEnAiles.setEnabled(False)
            self.ui.labelAngleDroitBas.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.labelAngleDroitHaut.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.labelAngleGaucheHaut.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.labelAngleGaucheBas.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.groupBoxPredimensionnement.setEnabled(False)
            self.ui.labelDessinEnPlan.setEnabled(False)
            self.ui.labelTitreDessinEnPlan.setEnabled(False)
            self.ui.labelDessinCoupesMur.setEnabled(False)
            self.ui.labelTitreDessinCoupesMur.setEnabled(False)
            self.ui.labelAvantPied.setEnabled(False)
            self.ui.labelAvantPied.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.inputAvantPied.setEnabled(False)
            self.ui.labelEpaisseurMur.setEnabled(False)
            self.ui.labelEpaisseurMur.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.inputEpaisseurMur.setEnabled(False)
            self.ui.labelHauteurSurFondation.setEnabled(False)
            self.ui.labelHauteurSurFondation.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.inputHauteurSurFondation.setEnabled(False)
            self.ui.labelPatin.setEnabled(False)
            self.ui.labelPatin.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.inputPatin.setEnabled(False)
            self.ui.labelTalon.setEnabled(False)
            self.ui.labelTalon.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.inputTalon.setEnabled(False)
            self.ui.labelLargeurBase.setEnabled(False)
            self.ui.labelLargeurBase.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.inputLargeurBase.setEnabled(False)
            self.ui.labelProfondeurAncrage.setEnabled(False)
            self.ui.labelProfondeurAncrage.setStyleSheet("color: rgb(109, 109, 109);")
            self.ui.inputProfondeurAncrage.setEnabled(False)
        else:
            self.ui.groupBoxAnglesMursEnAiles.setEnabled(True)
            self.ui.labelAngleDroitBas.setStyleSheet("color: rgb(0, 0, 255);")
            self.ui.labelAngleDroitHaut.setStyleSheet("color: rgb(0, 0, 255);")
            self.ui.labelAngleGaucheHaut.setStyleSheet("color: rgb(0, 0, 255);")
            self.ui.labelAngleGaucheBas.setStyleSheet("color: rgb(0, 0, 255);")
            self.ui.groupBoxPredimensionnement.setEnabled(True)
            self.ui.labelDessinEnPlan.setEnabled(True)
            self.ui.labelTitreDessinEnPlan.setEnabled(True)
            self.ui.labelDessinCoupesMur.setEnabled(True)
            self.ui.labelTitreDessinCoupesMur.setEnabled(True)
            self.ui.labelAvantPied.setEnabled(True)
            self.ui.labelAvantPied.setStyleSheet("color: rgb(0, 170, 0);")
            self.ui.inputAvantPied.setEnabled(True)
            self.ui.labelEpaisseurMur.setEnabled(True)
            self.ui.labelEpaisseurMur.setStyleSheet("color: rgb(0, 0, 255);")
            self.ui.inputEpaisseurMur.setEnabled(True)
            self.ui.labelHauteurSurFondation.setEnabled(True)
            self.ui.labelHauteurSurFondation.setStyleSheet("color: rgb(0, 170, 0);")
            self.ui.inputHauteurSurFondation.setEnabled(True)
            self.ui.labelPatin.setEnabled(True)
            self.ui.labelPatin.setStyleSheet("color: rgb(0, 0, 255);")
            self.ui.inputPatin.setEnabled(True)
            self.ui.labelTalon.setEnabled(True)
            self.ui.labelTalon.setStyleSheet("color: rgb(0, 0, 255);")
            self.ui.inputTalon.setEnabled(True)
            self.ui.labelLargeurBase.setEnabled(True)
            self.ui.labelLargeurBase.setStyleSheet("color: rgb(0, 170, 0);")
            self.ui.inputLargeurBase.setEnabled(True)
            self.ui.labelProfondeurAncrage.setEnabled(True)
            self.ui.labelProfondeurAncrage.setStyleSheet("color: rgb(0, 0, 255);")
            self.ui.inputProfondeurAncrage.setEnabled(True)
            
    def results(self):
        angle_predimensionnees = self.predimensionner_angles(self.ui.checkBoxPredimensionnementAngles.checkState())
        return {
            "alpha_grad_calc": angle_predimensionnees["alpha_grad_calc"] if angle_predimensionnees.get("alpha_grad_calc") else None,
            "alpha_grad_final": angle_predimensionnees["alpha_grad_final"] if angle_predimensionnees.get("alpha_grad_final") else None,
            "beta_grad_calc": angle_predimensionnees["beta_grad_calc"] if angle_predimensionnees.get("beta_grad_calc") else None,
            "beta_grad_final": angle_predimensionnees["beta_grad_final"] if angle_predimensionnees.get("beta_grad_final") else None,
            "phi1": float(self.ui.inputAngleDroitBas.text()) if self.ui.inputAngleDroitBas.text() else None,
            "phi2": float(self.ui.inputAngleDroitHaut.text()) if self.ui.inputAngleDroitHaut.text() else None,
            "phi3": float(self.ui.inputAngleGaucheHaut.text()) if self.ui.inputAngleGaucheHaut.text() else None,
            "phi4": float(self.ui.inputAngleGaucheBas.text()) if self.ui.inputAngleGaucheBas.text() else None,
            "epaisseur_mur_en_aile": float(self.ui.inputEpaisseurMur.text()) if self.ui.inputEpaisseurMur.text() else None,
            "profondeur_mur_en_aile": float(self.ui.inputProfondeurAncrage.text()) if self.ui.inputProfondeurAncrage.text() else None,
            "hauteur_mur_en_aile_sur_fondation": float(self.ui.inputHauteurSurFondation.text()) if self.ui.inputHauteurSurFondation.text() else None,
            "avant_pied_mur_en_aile": float(self.ui.inputAvantPied.text()) if self.ui.inputAvantPied.text() else None,
            "largeur_base_mur_en_aile": float(self.ui.inputLargeurBase.text()) if self.ui.inputLargeurBase.text() else None,
            "patin_semelle_mur_en_aile": float(self.ui.inputPatin.text()) if self.ui.inputPatin.text() else None,
            "talon_semelle_mur_en_aile": float(self.ui.inputTalon.text()) if self.ui.inputTalon.text() else None,
            "pas_de_murs_en_aile": True if self.ui.checkBoxSkipMursEnAile.checkState() == Qt.CheckState.Checked else False
        } 
   
    def predimensionner_angles(self,state):
        if state == Qt.CheckState.Checked:
            self.ui.inputAngleDroitBas.setReadOnly(True)
            self.ui.inputAngleDroitBas.setStyleSheet(u"background: #d0d0d0;")
            self.ui.inputAngleDroitHaut.setReadOnly(True)
            self.ui.inputAngleDroitHaut.setStyleSheet(u"background: #d0d0d0;")
            self.ui.inputAngleGaucheHaut.setReadOnly(True)
            self.ui.inputAngleGaucheHaut.setStyleSheet(u"background: #d0d0d0;")
            self.ui.inputAngleGaucheBas.setReadOnly(True)
            self.ui.inputAngleGaucheBas.setStyleSheet(u"background: #d0d0d0;")
                
            alpha_grad_calc = (15 + 0.03 * self.state.data["Géométrie"].get("largeur_ouverture",0.3)**2)
            if alpha_grad_calc < 15 :
                alpha_grad_final = 15
            else:
                alpha_grad_final = alpha_grad_calc
            alpha_deg = 0.9 * alpha_grad_final
            
            beta_grad_calc = 0.008 * (self.state.data["Voie portée"].get("biais_franchissement",100) + 25) * alpha_grad_calc
            if beta_grad_calc < 0.12 * (self.state.data["Voie portée"].get("biais_franchissement",100) + 25) :
                beta_grad_final = 0.12 * (self.state.data["Voie portée"].get("biais_franchissement",100) + 25)
            else:
                beta_grad_final = beta_grad_calc
            beta_deg = 0.9 * beta_grad_final

            self.ui.inputAngleDroitBas.setText(str(round(alpha_deg,2)))
            self.ui.inputAngleGaucheHaut.setText(str(round(alpha_deg,2))) 
            self.ui.inputAngleDroitHaut.setText(str(round(beta_deg,2)))
            self.ui.inputAngleGaucheBas.setText(str(round(beta_deg,2)))

            return {
                "alpha_grad_calc":alpha_grad_calc,
                "alpha_grad_final":alpha_grad_final,
                "alpha_deg":alpha_deg,
                "beta_grad_calc":beta_grad_calc,
                "beta_grad_final":beta_grad_final,
                "beta_deg":beta_deg,
            }
        elif state == Qt.CheckState.Unchecked:
            self.ui.inputAngleDroitBas.setReadOnly(False)
            self.ui.inputAngleDroitBas.setStyleSheet(u"background: #ffff;")
            self.ui.inputAngleDroitHaut.setReadOnly(False)
            self.ui.inputAngleDroitHaut.setStyleSheet(u"background: #ffff;")
            self.ui.inputAngleGaucheHaut.setReadOnly(False)
            self.ui.inputAngleGaucheHaut.setStyleSheet(u"background: #ffff;")
            self.ui.inputAngleGaucheBas.setReadOnly(False)
            self.ui.inputAngleGaucheBas.setStyleSheet(u"background: #ffff;")
            return {}
    
    def predimensionner_mur(self,state):
        if state == Qt.CheckState.Checked:
            if not self.ui.inputHauteurSurFondation.text() or float(self.ui.inputHauteurSurFondation.text()) == 0.0 :
                QMessageBox.warning(self, "Informations manquantes", "Pour prédimensionner, veuillez préciser la hauteur du mur sur fondation")
                self.ui.checkBoxPredimensionnementMur.setCheckState(Qt.CheckState.Unchecked)
                return
            
            min_h_sur_fondation = self.state.data["Géométrie"].get("hauteur_ouverture",3) + self.state.data["Géométrie"].get("epaisseur_radier",0.3) + self.state.data["Géométrie"].get("epaisseur_tablier",0.3)
            if float(self.ui.inputHauteurSurFondation.text()) < round(min_h_sur_fondation,2):
                QMessageBox.warning(self, "Erreur d'assignation", f"La hauteur sur fondation du mur ne peut pas être inférieur à {round(min_h_sur_fondation,2)} m( Epaisseur tablier + Hauteur ouverture du dalot + Epaisseur radier ) ! Veuillze corriger sa valeur pour continuer le prédimensionnement")
                self.ui.checkBoxPredimensionnementMur.setCheckState(Qt.CheckState.Unchecked)
                return
            
            else:
                self.ui.inputEpaisseurMur.setReadOnly(True)
                self.ui.inputEpaisseurMur.setStyleSheet(u"background: #d0d0d0;")
                self.ui.inputPatin.setReadOnly(True)
                self.ui.inputPatin.setStyleSheet(u"background: #d0d0d0;")
                self.ui.inputTalon.setReadOnly(True)
                self.ui.inputTalon.setStyleSheet(u"background: #d0d0d0;")
                self.ui.inputProfondeurAncrage.setReadOnly(True)
                self.ui.inputProfondeurAncrage.setStyleSheet(u"background: #d0d0d0;")
                
                if self.state.data["Géométrie"].get("hauteur_ouverture",3) <= 3:
                    D = 1
                else:
                    D = 1.5
                self.ui.inputProfondeurAncrage.setText(str(D))
                
                H = float(self.ui.inputHauteurSurFondation.text()) + D
                self.ui.inputEpaisseurMur.setText(str(round(H/12,2)))
                self.ui.inputPatin.setText(str(custom_round_to_2_decimals(H/8)))
                self.ui.inputTalon.setText(str(str(round(0.20 + 0.45 * H - float(self.ui.inputPatin.text()) - float(self.ui.inputEpaisseurMur.text()),2))))
                
        elif state == Qt.CheckState.Unchecked:
            self.ui.inputEpaisseurMur.setReadOnly(False)
            self.ui.inputEpaisseurMur.setStyleSheet(u"background: #ffffff;")
            self.ui.inputPatin.setReadOnly(False)
            self.ui.inputPatin.setStyleSheet(u"background: #ffffff;")
            self.ui.inputTalon.setReadOnly(False)
            self.ui.inputTalon.setStyleSheet(u"background: #ffffff;")
            self.ui.inputProfondeurAncrage.setReadOnly(False)
            self.ui.inputProfondeurAncrage.setStyleSheet(u"background: #ffffff;")

    def validate(self):
        state = self.ui.checkBoxSkipMursEnAile.checkState()
        if state == Qt.CheckState.Unchecked:
            if (not self.ui.inputAngleDroitBas.text() or not self.ui.inputAngleDroitHaut.text() or not self.ui.inputAngleGaucheHaut.text() or not self.ui.inputAngleGaucheBas.text() 
                or not self.ui.inputEpaisseurMur.text() or not self.ui.inputProfondeurAncrage.text() or not self.ui.inputAvantPied.text() or not self.ui.inputLargeurBase.text()
                or not self.ui.inputPatin.text() or not self.ui.inputTalon.text()):
                QMessageBox.warning(self, "Informations manquantes", "Vous avez oublié de remplir un(plusieurs) champ(s). Veuillez le(s) remplir")
                return
            
            if float(self.ui.inputAngleDroitBas.text()) < 13.5 or float(self.ui.inputAngleGaucheHaut.text()) < 13.5:
                QMessageBox.warning(self, "Erreur d'assignation", "Les angles 𝜑1 et 𝜑3 ne doievent pas être inférieurs à 13.5° ! Veuillze corriger leurs valeurs ")
                return
            
            min_beta = 0.9 * 0.12 * (self.state.data["Voie portée"].get("angle_franchissement",100) + 25)
            if float(self.ui.inputAngleDroitHaut.text()) < round(min_beta,2) or float(self.ui.inputAngleGaucheBas.text()) < min_beta:
                QMessageBox.warning(self, "Erreur d'assignation", f"Les angles 𝜑2 et 𝜑4 ne doievent pas être inférieurs à {min_beta}° ! Veuillze corriger leurs valeurs ")
                return
            
            min_h_sur_fondation = self.state.data["Géométrie"].get("hauteur_ouverture",3) + self.state.data["Géométrie"].get("epaisseur_radier",0.3) + self.state.data["Géométrie"].get("epaisseur_tablier",0.3)
            if float(self.ui.inputHauteurSurFondation.text()) < round(min_h_sur_fondation,2):
                QMessageBox.warning(self, "Erreur d'assignation", f"La hauteur sur fondation du mur ne peut pas être inférieur à {round(min_h_sur_fondation,2)} m( Epaisseur tablier + Hauteur ouverture du dalot + Epaisseur radier ) ! Veuillze corriger sa valeur ")
                return
            
            if float(self.ui.inputEpaisseurMur.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "L'épaisseur du mur ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                return
            if float(self.ui.inputProfondeurAncrage.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "La profondeur d'ancrage ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                return
            if float(self.ui.inputLargeurBase.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "La largeur à la base du mur ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                return
            if float(self.ui.inputPatin.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "Le patin de la semelle ne peut pas être nul ! Veuillez lui donner une valeur non nulle")
                return
            if float(self.ui.inputTalon.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "Le talon de la semelle ne peut pas être nul ! Veuillez lui donner une valeur non nulle")
                return
        
        self.state.update("Murs en aile",self.results())
        self.accept()
        self.manager.next()
    
    def go_previous(self):
        self.state.update("Murs en aile",self.results())
        self.accept()
        self.manager.previous()

    def end_validate(self):
        state = self.ui.checkBoxSkipMursEnAile.checkState()
        if state == Qt.CheckState.Unchecked:
            if (not self.ui.inputAngleDroitBas.text() or not self.ui.inputAngleDroitHaut.text() or not self.ui.inputAngleGaucheHaut.text() or not self.ui.inputAngleGaucheBas.text() 
                or not self.ui.inputEpaisseurMur.text() or not self.ui.inputProfondeurAncrage.text() or not self.ui.inputAvantPied.text() or not self.ui.inputLargeurBase.text()
                or not self.ui.inputPatin.text() or not self.ui.inputTalon.text()):
                QMessageBox.warning(self, "Informations manquantes", "Vous avez oublié de remplir un(plusieurs) champ(s). Veuillez le(s) remplir")
                return
            
            if float(self.ui.inputAngleDroitBas.text()) < 13.5 or float(self.ui.inputAngleGaucheHaut.text()) < 13.5:
                QMessageBox.warning(self, "Erreur d'assignation", "Les angles 𝜑1 et 𝜑3 ne doievent pas être inférieurs à 13.5° ! Veuillze corriger leurs valeurs ")
                return
            
            min_beta = 0.9 * 0.12 * (self.state.data["Voie portée"].get("angle_franchissement",100) + 25)
            if float(self.ui.inputAngleDroitHaut.text()) < round(min_beta,2) or float(self.ui.inputAngleGaucheBas.text()) < min_beta:
                QMessageBox.warning(self, "Erreur d'assignation", f"Les angles 𝜑2 et 𝜑4 ne doievent pas être inférieurs à {min_beta}° ! Veuillze corriger leurs valeurs ")
                return
            
            min_h_sur_fondation = self.state.data["Géométrie"].get("hauteur_ouverture",3) + self.state.data["Géométrie"].get("epaisseur_radier",0.3) + self.state.data["Géométrie"].get("epaisseur_tablier",0.3)
            if float(self.ui.inputHauteurSurFondation.text()) < round(min_h_sur_fondation,2):
                QMessageBox.warning(self, "Erreur d'assignation", f"La hauteur sur fondation du mur ne peut pas être inférieur à {min_h_sur_fondation} m( Epaisseur tablier + Hauteur ouverture du dalot + Epaisseur radier ) ! Veuillze corriger sa valeur ")
                return
            
            if float(self.ui.inputEpaisseurMur.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "L'épaisseur du mur ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                return
            if float(self.ui.inputProfondeurAncrage.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "La profondeur d'ancrage ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                return
            if float(self.ui.inputLargeurBase.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "La largeur à la base du mur ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                return
            if float(self.ui.inputPatin.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "Le patin de la semelle ne peut pas être nul ! Veuillez lui donner une valeur non nulle")
                return
            if float(self.ui.inputTalon.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "Le talon de la semelle ne peut pas être nul ! Veuillez lui donner une valeur non nulle")
                return
        
        self.state.update("Murs en aile",self.results())    
        self.accept()
        if self.state.data.get("WaitForRemakeCanvas"):        
            QTimer.singleShot(1000, self.manager.parent.update_canvas_)
            self.state.update("WaitForRemakeCanvas",False)
    
    def closeEvent(self,event):
        state = self.ui.checkBoxSkipMursEnAile.checkState()
        if state == Qt.CheckState.Unchecked:
            if (not self.ui.inputAngleDroitBas.text() or not self.ui.inputAngleDroitHaut.text() or not self.ui.inputAngleGaucheHaut.text() or not self.ui.inputAngleGaucheBas.text() 
                or not self.ui.inputEpaisseurMur.text() or not self.ui.inputProfondeurAncrage.text() or not self.ui.inputAvantPied.text() or not self.ui.inputLargeurBase.text()
                or not self.ui.inputPatin.text() or not self.ui.inputTalon.text()):
                QMessageBox.warning(self, "Informations manquantes", "Vous avez oublié de remplir un(plusieurs) champ(s). Veuillez le(s) remplir")
                event.ignore()
                return
            
            if float(self.ui.inputAngleDroitBas.text()) < 13.5 or float(self.ui.inputAngleGaucheHaut.text()) < 13.5:
                QMessageBox.warning(self, "Erreur d'assignation", "Les angles 𝜑1 et 𝜑3 ne doievent pas être inférieurs à 13.5° ! Veuillze corriger leurs valeurs ")
                event.ignore()
                return
            
            min_beta = 0.9 * 0.12 * (self.state.data["Voie portée"].get("angle_franchissement",100) + 25)
            if float(self.ui.inputAngleDroitHaut.text()) < round(min_beta,2) or float(self.ui.inputAngleGaucheBas.text()) < min_beta:
                QMessageBox.warning(self, "Erreur d'assignation", f"Les angles 𝜑2 et 𝜑4 ne doievent pas être inférieurs à {min_beta}° ! Veuillze corriger leurs valeurs ")
                event.ignore()
                return
            
            min_h_sur_fondation = self.state.data["Géométrie"].get("hauteur_ouverture",3) + self.state.data["Géométrie"].get("epaisseur_radier",0.3) + self.state.data["Géométrie"].get("epaisseur_tablier",0.3)
            if float(self.ui.inputHauteurSurFondation.text()) < round(min_h_sur_fondation,2):
                QMessageBox.warning(self, "Erreur d'assignation", f"La hauteur sur fondation du mur ne peut pas être inférieur à {round(min_h_sur_fondation,2)} m( Epaisseur tablier + Hauteur ouverture du dalot + Epaisseur radier ) ! Veuillze corriger sa valeur ")
                event.ignore()
                return
            
            if float(self.ui.inputEpaisseurMur.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "L'épaisseur du mur ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                event.ignore()
                return
            if float(self.ui.inputProfondeurAncrage.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "La profondeur d'ancrage ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                event.ignore()
                return
            if float(self.ui.inputLargeurBase.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "La largeur à la base du mur ne peut pas être nulle ! Veuillez lui donner une valeur non nulle")
                event.ignore()
                return
            if float(self.ui.inputPatin.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "Le patin de la semelle ne peut pas être nul ! Veuillez lui donner une valeur non nulle")
                event.ignore()
                return
            if float(self.ui.inputTalon.text()) == 0:
                QMessageBox.warning(self, "Erreur d'assignation", "Le talon de la semelle ne peut pas être nul ! Veuillez lui donner une valeur non nulle")
                event.ignore()
                return
        
        self.state.update("Murs en aile",self.results())
        if self.is_new_project:
            self.accept()
            self.manager.next()
        else:
            event.accept()
            if self.state.data.get("WaitForRemakeCanvas"):        
                self.state.update("WaitForRemakeCanvas",False) 
                QTimer.singleShot(1000, self.manager.parent.update_canvas_)
            
    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.boutonTerminer.setEnabled(False)
        else:
            self.ui.boutonTerminer.setEnabled(True)
            self.ui.boutonTerminer.setDefault(True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = MursEnAileDialog()
    dialog.show()
    sys.exit(app.exec())