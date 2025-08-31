from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize, Qt
from pathlib import Path
import sys
import math
import os
import pandas as pd

# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.generated.hydraulique import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import dalot_default_state
from artworks.utils.validators import float_validator
from artworks.data.constants import *
from artworks.utils.maths import *
from artworks.utils.paths import resource_path

class HydrauliqueDialog(QDialog):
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
        dialog_icon.addFile("assets/pngs-icons/hydraulic-sizing-icon.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.setWindowTitle("Hydraulique")
        
    def init_from_state(self):
        L = self.state.data["Géométrie"].get("largeur_ouverture") 
        H = self.state.data["Géométrie"].get("hauteur_ouverture")
        H_fic = self.state.data["Hydraulique"].get("hauteur_fictive")
        L_fic = self.state.data["Hydraulique"].get("largeur_fictive")
        A_fic = self.state.data["Hydraulique"].get("section_fictive")
        Q = self.state.data["Hydraulique"].get("debit_deau")
        Qu = self.state.data["Hydraulique"].get("debit_unitaire")
        H1 = self.state.data["Hydraulique"].get("hauteur_amont")
        Ic = self.state.data["Hydraulique"].get("pente_critique")
        Vr = self.state.data["Hydraulique"].get("vitesse_reelle_ecoulement")
        
        if self.state.data["Hydraulique"].get("continuer_avec_sections_hydrauliques"):
            self.ui.checkBoxContinueWithCorrected.setCheckState(Qt.CheckState.Checked)
            
        if self.state.data["Hydraulique"].get("pas_de_dimensionnement_hydraulique"):
            self.ui.checkBoxSkipDimensionnementHydraulique.setCheckState(Qt.CheckState.Checked)
            self.skip_hydraulic_sizing(Qt.CheckState.Checked)
    
        if H_fic != None:
            self.ui.inputHauteurFictive.setText(str(H_fic))
        elif H != None:
            self.ui.inputHauteurFictive.setText(str(H))
        
        if L_fic != None:
            self.ui.inputLargeurFictive.setText(str(L_fic))
        elif L != None:
            self.ui.inputLargeurFictive.setText(str(L))
            
        if A_fic != None:
            self.ui.inputSectionFictive.setText(str(A_fic))
        elif L != None and H != None:
            self.ui.inputSectionFictive.setText(str(L*H))
        
        if Q != None:
            self.ui.inputDebitDeau.setText(str(Q))
            
        if Qu != None:
            self.ui.inputDebitUnitaire.setText(str(Qu))
            
        if H1 != None:
            self.ui.inputHauteurDeauAmont.setText(str(H1))
            
        if Ic != None:
            self.ui.inputPenteCritique.setText(str(Ic))
            
        if Vr != None:
            self.ui.inputVitesseEcoulement.setText(str(Vr))
            self.update_V_background(str(Vr))

    def init_validators(self):
        self.ui.inputDebitDeau.setValidator(float_validator)
        self.ui.inputDebitUnitaire.setValidator(float_validator)
        self.ui.inputHauteurFictive.setValidator(float_validator)
        self.ui.inputLargeurFictive.setValidator(float_validator)
        self.ui.inputSectionFictive.setValidator(float_validator)
        self.ui.inputHauteurDeauAmont.setValidator(float_validator)
        self.ui.inputPenteCritique.setValidator(float_validator)
        self.ui.inputVitesseEcoulement.setValidator(float_validator)
        
    def connect_slots(self):
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
        self.ui.inputDebitDeau.textChanged.connect(self.calc_parametres_hydrauliques)
        self.ui.inputHauteurFictive.textChanged.connect(self.calc_parametres_hydrauliques)
        self.ui.inputLargeurFictive.textChanged.connect(self.calc_parametres_hydrauliques)
        self.ui.inputSectionFictive.textChanged.connect(self.calc_parametres_hydrauliques)
        self.ui.inputHauteurFictive.textChanged.connect(self.update_section_fictive)
        self.ui.inputLargeurFictive.textChanged.connect(self.update_section_fictive)
        self.ui.inputVitesseEcoulement.textChanged.connect(self.update_V_background)
        self.ui.checkBoxSkipDimensionnementHydraulique.checkStateChanged.connect(self.skip_hydraulic_sizing)
    
    def update_section_fictive(self):
        if self.ui.inputLargeurFictive.text() != "" and self.ui.inputHauteurFictive.text() != "" :
            self.ui.inputSectionFictive.setText(str(round(float(self.ui.inputLargeurFictive.text()) * float(self.ui.inputHauteurFictive.text()), 2)))
        
    def calc_parametres_hydrauliques(self):
        N = self.state.data["Géométrie"].get("nombre_ouvertures",2)
        
        if self.ui.inputSectionFictive.text() != "" and self.ui.inputHauteurFictive.text() != "" and self.ui.inputLargeurFictive.text() != "" and self.ui.inputDebitDeau.text() != "" :
            A = float(self.ui.inputSectionFictive.text())
            D = float(self.ui.inputHauteurFictive.text())
            B = float(self.ui.inputLargeurFictive.text())
            Q = float(self.ui.inputDebitDeau.text())
            q = round(Q/N,4)
            self.ui.inputDebitUnitaire.setText(str(q))
            Q_ad_H = round(q / (A * math.sqrt(2 * 9.8 * D) ), 2)
            print("Q*_H =",Q_ad_H)
            Q_ad_I = round(q / math.sqrt(9.8 * B**5) , 2)
            print("Q*_I =",Q_ad_I)
            
            if self.state.data["Murs en aile"].get("pas_de_murs_en_aile"):
                H_ad_csv_path = resource_path(os.path.join("artworks","data", "csv", "abaque-H_ad-dalot-rect(sans_murs_en_aile).csv"))
            else:
                H_ad_csv_path = resource_path(os.path.join("artworks","data", "csv", "abaque-H_ad-dalot-rect(avec_murs_en_aile).csv"))

            resource_path(os.path.join("artworks","data", "csv", "abaque-V_ad-dalot-rect.csv"))
            I_ad_csv_path = resource_path(os.path.join("artworks","data", "csv", "abaque-I_ad-dalot-rect.csv"))
            V_ad_csv_path = resource_path(os.path.join("artworks","data", "csv", "abaque-V_ad-dalot-rect.csv"))
            
            df_H_ad = pd.read_csv(H_ad_csv_path)
            df_I_ad = pd.read_csv(I_ad_csv_path)
            df_V_ad = pd.read_csv(V_ad_csv_path)
                
            df_H_ad["x"] = df_H_ad["x"].str.replace(',','.').astype(float)
            df_H_ad["y"] = df_H_ad["y"].str.replace(',','.').astype(float)
            df_I_ad["x"] = df_I_ad["x"].str.replace(',','.').astype(float)
            df_I_ad["y"] = df_I_ad["y"].str.replace(',','.').astype(float)
            df_V_ad["x"] = df_V_ad["x"].str.replace(',','.').astype(float)
            df_V_ad["y"] = df_V_ad["y"].str.replace(',','.').astype(float)
            # Trouver les points les plus proches
            HX1c, HX2c, HY1c, HY2c = find_x_nearest_points(df_H_ad, Q_ad_H)
            IX1c, IX2c, IY1c, IY2c = find_x_nearest_points(df_I_ad, Q_ad_I)
            # Calculer l'interpolation
            H_ad = log_interpolate(Q_ad_H, HX1c, HX2c, HY1c, HY2c)
            I_ad = log_interpolate(Q_ad_I, IX1c, IX2c, IY1c, IY2c)
            print("H* =",round(H_ad,2))
            print("I* =",round(I_ad,2))
            H1 = H_ad * D
            Ic = I_ad * 9.8 / ( D**(1/3) * 70**2)
            
            Q_ad_V = round(q / (70 * Ic**(0.5) * B**(8/3) ), 2)
            VX1c, VX2c, VY1c, VY2c = find_x_nearest_points(df_V_ad, Q_ad_V)
            V_ad = log_interpolate(Q_ad_V, VX1c, VX2c, VY1c, VY2c)
            V = V_ad * 70 * Ic**(0.5) * B**(2/3)
            print("Q*_V =",Q_ad_V)
            print("V* =",V_ad)
            
            self.ui.inputHauteurDeauAmont.setText(str(round(H1,2)))
            self.ui.inputPenteCritique.setText(str(round(Ic,6)))
            self.ui.inputVitesseEcoulement.setText(str(round(V,3)))
            return {
                "Q_ad_H": Q_ad_H,
                "Q_ad_I": Q_ad_I,
                "Q_ad_V": Q_ad_V,
                "H_ad": H_ad,
                "I_ad": I_ad,
                "V_ad": V_ad
            }
        else: 
            return {}
        
    def skip_hydraulic_sizing(self, state):
        if state == Qt.CheckState.Checked :
            self.ui.groupBoxDimensionnementHydraulique.setEnabled(False)
            self.ui.groupBoxDimensionsOuverture.setEnabled(False)
            self.ui.groupBoxParametresHydrologiques.setEnabled(False)
            self.ui.checkBoxContinueWithCorrected.setEnabled(False)
        else:
            self.ui.groupBoxDimensionnementHydraulique.setEnabled(True)
            self.ui.groupBoxDimensionsOuverture.setEnabled(True)
            self.ui.groupBoxParametresHydrologiques.setEnabled(True)
            self.ui.checkBoxContinueWithCorrected.setEnabled(True)
    
    def update_V_background(self,text):
        if text != "":
            if float(text) < 4 :
                self.ui.inputVitesseEcoulement.setStyleSheet("background-color: rgba(0, 208, 0, 108);")
                self.ui.checkBoxContinueWithCorrected.setEnabled(True)
            else:
                self.ui.checkBoxContinueWithCorrected.setCheckState(Qt.CheckState.Unchecked)
                self.ui.checkBoxContinueWithCorrected.setEnabled(False)
                self.ui.inputVitesseEcoulement.setStyleSheet("background-color: rgba(229, 0, 0, 108);")
        else:
            self.ui.inputVitesseEcoulement.setStyleSheet("background-color: #d0d0d0;")
                
    def validate(self):
        state = self.ui.checkBoxSkipDimensionnementHydraulique.checkState()
        if state == Qt.CheckState.Unchecked:
            if not self.ui.inputLargeurFictive.text() or not self.ui.inputHauteurFictive.text() or not self.ui.inputDebitDeau.text() :
                QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
                return
            
            if self.ui.checkBoxContinueWithCorrected.checkState() == Qt.CheckState.Checked:
                if self.is_new_project:
                    msg_box = QMessageBox(self)
                    msg_box.setIcon(QMessageBox.Icon.Warning)
                    msg_box.setWindowTitle("Avertissement")
                    msg_box.setText(f"Les nouvelles dimensions vont changer les données de géométrie du dalot(largeur, hauteur, épaisseur). Acceptez vous continuer avec ces données ? ")

                    btn_accepter = msg_box.addButton("Accepter", QMessageBox.ButtonRole.YesRole)
                    btn_refuser = msg_box.addButton("Refuser", QMessageBox.ButtonRole.NoRole)
                    msg_box.setDefaultButton(btn_refuser)

                    msg_box.exec()
                    if msg_box.clickedButton() == btn_accepter:
                        new_et = self.calcul_new_thicknesses("Tablier")
                        new_ep = self.calcul_new_thicknesses("Piédroit")
                        print(new_et)
                        self.state.update("Géométrie", {
                            "nombre_ouvertures":self.state.data["Géométrie"].get("nombre_ouvertures"),
                            "epaisseur_tablier":new_et,
                            "epaisseur_tablier_non_corrigee":None,
                            "epaisseur_radier":new_et,
                            "epaisseur_radier_non_corrigee":None,
                            "epaisseur_piedroit": new_ep,
                            "epaisseur_piedroit_non_corrigee":None,
                            "hauteur_ouverture":float(self.ui.inputHauteurFictive.text()),
                            "largeur_ouverture":float(self.ui.inputLargeurFictive.text())
                        })
                    else:
                        self.ui.checkBoxContinueWithCorrected.setCheckState(Qt.CheckState.Checked)
                else:
                    new_et = self.calcul_new_thicknesses("Tablier")
                    new_ep = self.calcul_new_thicknesses("Piédroit")
                    self.state.update("Géométrie", {
                        "nombre_ouvertures":self.state.data["Géométrie"].get("nombre_ouvertures"),
                        "epaisseur_tablier":new_et,
                        "epaisseur_tablier_non_corrigee":None,
                        "epaisseur_radier":new_et,
                        "epaisseur_radier_non_corrigee":None,
                        "epaisseur_piedroit": new_ep,
                        "epaisseur_piedroit_non_corrigee":None,
                        "hauteur_ouverture":float(self.ui.inputHauteurFictive.text()),
                        "largeur_ouverture":float(self.ui.inputLargeurFictive.text())
                    })
                    
        self.state.update("Hydraulique",self.results())
        self.accept()
        self.manager.next()
    
    def end_validate(self):
        state = self.ui.checkBoxSkipDimensionnementHydraulique.checkState()
        if state == Qt.CheckState.Unchecked:
            if not self.ui.inputLargeurFictive.text() or not self.ui.inputHauteurFictive.text() or not self.ui.inputDebitDeau.text() :
                QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
                return
            
            if self.ui.checkBoxContinueWithCorrected.checkState() == Qt.CheckState.Checked:
                new_et = self.calcul_new_thicknesses("Tablier")
                new_ep = self.calcul_new_thicknesses("Piédroit")
                self.state.update("Géométrie", {
                    "nombre_ouvertures":self.state.data["Géométrie"].get("nombre_ouvertures"),
                    "epaisseur_tablier":new_et,
                    "epaisseur_tablier_non_corrigee":None,
                    "epaisseur_radier":new_et,
                    "epaisseur_radier_non_corrigee":None,
                    "epaisseur_piedroit": new_ep,
                    "epaisseur_piedroit_non_corrigee":None,
                    "hauteur_ouverture":float(self.ui.inputHauteurFictive.text()),
                    "largeur_ouverture":float(self.ui.inputLargeurFictive.text())
                })
                    
        self.state.update("Hydraulique",self.results())
        self.accept()
    
    def go_previous(self):
        self.state.update("Hydraulique",self.results())
        self.accept()
        self.manager.previous()
    
    def calcul_new_thicknesses(self,part):
        l = float(self.ui.inputLargeurFictive.text())
        h = float(self.ui.inputHauteurFictive.text())
        if part == "Tablier" or part == "Radier":
            min_range = math.ceil(100 * l/12)
            max_range = math.ceil(100 * l /10)
                
            for i in range(min_range,max_range + 1):
                if i%5 == 0:
                    return round(i/100, 2)
            
        elif part == "Piédroit":
            min_range = math.ceil(100 * h/12 )
            max_range = math.ceil(100 * h /10)
                
            for i in range(min_range,max_range + 1):
                if i%5 == 0:
                    return round(i/100, 2)
                    
    
    def results(self):
        valeurs_adimensionnelles = self.calc_parametres_hydrauliques() 
        return {
            "hauteur_fictive": float(self.ui.inputHauteurFictive.text()) if self.ui.inputHauteurFictive.text() != "" else None,
            "largeur_fictive": float(self.ui.inputLargeurFictive.text()) if self.ui.inputLargeurFictive.text() != "" else None,
            "section_fictive": float(self.ui.inputSectionFictive.text()) if self.ui.inputSectionFictive.text() != "" else None,
            "debit_deau": float(self.ui.inputDebitDeau.text()) if self.ui.inputDebitDeau.text() != "" else None,
            "debit_unitaire": float(self.ui.inputDebitUnitaire.text()) if self.ui.inputDebitUnitaire.text() != "" else None,
            "debit_adimensionnelle_hauteur_amont": valeurs_adimensionnelles.get("Q_ad_H"),
            "hauteur_adimensionnelle_amont": valeurs_adimensionnelles.get("H_ad"),
            "hauteur_amont": float(self.ui.inputHauteurDeauAmont.text()) if self.ui.inputHauteurDeauAmont.text() != "" else None,
            "debit_adimensionnelle_pente_critique": valeurs_adimensionnelles.get("Q_ad_I"),
            "pente_adimensionnelle_critique": valeurs_adimensionnelles.get("I_ad"),
            "pente_critique": float(self.ui.inputPenteCritique.text()) if self.ui.inputPenteCritique.text() != "" else None,
            "debit_adimensionnelle_vitesse_reelle_ecoulement": valeurs_adimensionnelles.get("Q_ad_V"),
            "vitesse_adimensionnelle_reelle_ecoulement": valeurs_adimensionnelles.get("V_ad"),
            "vitesse_reelle_ecoulement": float(self.ui.inputVitesseEcoulement.text()) if self.ui.inputVitesseEcoulement.text() != "" else None,
            "pas_de_dimensionnement_hydraulique": True if self.ui.checkBoxSkipDimensionnementHydraulique.checkState() == Qt.CheckState.Checked else False,
            "continuer_avec_sections_hydrauliques": True if self.ui.checkBoxContinueWithCorrected.checkState() == Qt.CheckState.Checked else False
        }
    
    def closeEvent(self, event):
        state = self.ui.checkBoxSkipDimensionnementHydraulique.checkState()
        if state == Qt.CheckState.Unchecked:
            if not self.ui.inputLargeurFictive.text() or not self.ui.inputHauteurFictive.text() or not self.ui.inputDebitDeau.text() :
                QMessageBox.warning(self, "Informations manquantes", "Veuillez remplir tous les champs obligatoires(*)")
                event.ignore()
                return
            
            if self.ui.checkBoxContinueWithCorrected.checkState() == Qt.CheckState.Checked:
                if self.is_new_project:
                    QMessageBox.warning(self, "Avertissement", "Les nouvelles dimensions vont changer l'épaisseur des composants du dalot")
                    
                    msg_box = QMessageBox(self)
                    msg_box.setIcon(QMessageBox.Icon.Warning)
                    msg_box.setWindowTitle("Avertissement")
                    msg_box.setText(f"Les nouvelles dimensions vont changer les données de géométrie du dalot(largeur, hauteur, épaisseur). Acceptez vous continuer avec ces données ? ")

                    btn_accepter = msg_box.addButton("Accepter", QMessageBox.ButtonRole.YesRole)
                    btn_refuser = msg_box.addButton("Refuser", QMessageBox.ButtonRole.NoRole)
                    msg_box.setDefaultButton(btn_refuser)

                    msg_box.exec()
                    if msg_box.clickedButton() == btn_accepter:
                        new_et = self.calcul_new_thicknesses("Tablier")
                        new_ep = self.calcul_new_thicknesses("Piédroit")
                        self.state.update("Géométrie", {
                            "nombre_ouvertures":self.state.data["Géométrie"].get("nombre_ouvertures"),
                            "epaisseur_tablier":new_et,
                            "epaisseur_tablier_non_corrigee":None,
                            "epaisseur_radier":new_et,
                            "epaisseur_radier_non_corrigee":None,
                            "epaisseur_piedroit": new_ep,
                            "epaisseur_piedroit_non_corrigee":None,
                            "hauteur_ouverture":float(self.ui.inputHauteurFictive.text()),
                            "largeur_ouverture":float(self.ui.inputLargeurFictive.text())
                        })
                else:
                    new_et = self.calcul_new_thicknesses("Tablier")
                    new_ep = self.calcul_new_thicknesses("Piédroit")
                    self.state.update("Géométrie", {
                        "nombre_ouvertures":self.state.data["Géométrie"].get("nombre_ouvertures"),
                        "epaisseur_tablier":new_et,
                        "epaisseur_tablier_non_corrigee":None,
                        "epaisseur_radier":new_et,
                        "epaisseur_radier_non_corrigee":None,
                        "epaisseur_piedroit": new_ep,
                        "epaisseur_piedroit_non_corrigee":None,
                        "hauteur_ouverture":float(self.ui.inputHauteurFictive.text()),
                        "largeur_ouverture":float(self.ui.inputLargeurFictive.text())
                    })
                    
        self.state.update("Hydraulique",self.results())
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
    dialog = HydrauliqueDialog()
    dialog.show()
    sys.exit(app.exec())