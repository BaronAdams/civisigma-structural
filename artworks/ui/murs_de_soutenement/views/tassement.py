from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
from PySide6.QtCore import Qt, QRect, QTimer
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.tassement import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state

class TassementDialog(QDialog):
    def __init__(self, manager=None, state = mur_soutenement_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.fig, self.ax = plt.subplots(figsize=(5, 7))  # Figure + Axe principal
        self.canvas = FigureCanvas(self.fig)              # Intégrer dans Qt
        self.ui.layoutDessin.addWidget(self.canvas, 2)             # Ratio 2 sur 3
        self.ui.scrollAreaSolHeterogene.hide()
        self.ui.boutonSuivant.setDefault(True)
        self.type_sol = "homogene"
        self.ax2 = None 
            
        self.state = state
        self.is_new_project = is_new_project
        self.manager = manager
            
        self.init_from_state()
        self.enable_disable_end_button()
        self.connect_slots()
        QTimer.singleShot(500, self.update_plot)
        
    def init_from_state(self):
        if self.state.data["Paramètres tassement"].get("angle_beta_i"):
            self.ui.inputBetai.setText(str(self.state.data["Paramètres tassement"].get("angle_beta_i")))
            
        if self.state.data["Paramètres tassement"].get("distance_d"):
            self.ui.inputBetai.setText(str(self.state.data["Paramètres tassement"].get("distance_d")))
            
        if self.state.data["Géométrie"].get("largeur_semelle"):
            self.ui.inputB.setText(str(self.state.data["Géométrie"].get("largeur_semelle")))
            
        if self.state.data["Terrains"].get("profondeur_ancrage_semelle"):
            self.ui.inputD.setText(str(self.state.data["Terrains"].get("profondeur_ancrage_semelle")))
        
        self.type_sol = self.state.data["Paramètres tassement"].get("type_sol","homogene")
        if self.type_sol == "homogene":
            if self.state.data["Paramètres tassement"].get("Em"):
                self.ui.inputEm.setText(str(self.state.data["Paramètres tassement"].get("Em")))    
            if self.state.data["Paramètres tassement"].get("PLim_eq"):
                self.ui.inputPLim_eq.setText(str(self.state.data["Paramètres tassement"].get("PLim_eq")))
        else:
            if self.state.data["Paramètres tassement"].get("E1"):
                self.ui.inputE1.setText(str(self.state.data["Paramètres tassement"].get("E1")))
            if self.state.data["Paramètres tassement"].get("PLim1"):
                self.ui.inputPLim1.setText(str(self.state.data["Paramètres tassement"].get("PLim1")))
           
            if self.state.data["Paramètres tassement"].get("E2"):
                self.ui.inputE2.setText(str(self.state.data["Paramètres tassement"].get("E2")))
            if self.state.data["Paramètres tassement"].get("PLim2"):
                self.ui.inputPLim2.setText(str(self.state.data["Paramètres tassement"].get("PLim2")))
            
            if self.state.data["Paramètres tassement"].get("E3"):
                self.ui.inputE3.setText(str(self.state.data["Paramètres tassement"].get("E3")))
            if self.state.data["Paramètres tassement"].get("PLim3"):
                self.ui.inputPLim3.setText(str(self.state.data["Paramètres tassement"].get("PLim3")))
            
            if self.state.data["Paramètres tassement"].get("E4"):
                self.ui.inputE4.setText(str(self.state.data["Paramètres tassement"].get("E4")))
            if self.state.data["Paramètres tassement"].get("PLim4"):
                self.ui.inputPLim4.setText(str(self.state.data["Paramètres tassement"].get("PLim4")))
            
            if self.state.data["Paramètres tassement"].get("E5"):
                self.ui.inputE5.setText(str(self.state.data["Paramètres tassement"].get("E5")))
            if self.state.data["Paramètres tassement"].get("PLim5"):
                self.ui.inputPLim5.setText(str(self.state.data["Paramètres tassement"].get("PLim5")))
            
            if self.state.data["Paramètres tassement"].get("E6"):
                self.ui.inputE6.setText(str(self.state.data["Paramètres tassement"].get("E6")))
            if self.state.data["Paramètres tassement"].get("PLim6"):
                self.ui.inputPLim6.setText(str(self.state.data["Paramètres tassement"].get("PLim6")))
            
            if self.state.data["Paramètres tassement"].get("E7"):
                self.ui.inputE7.setText(str(self.state.data["Paramètres tassement"].get("E7")))
            if self.state.data["Paramètres tassement"].get("PLim7"):
                self.ui.inputPLim7.setText(str(self.state.data["Paramètres tassement"].get("PLim7")))
            
            if self.state.data["Paramètres tassement"].get("E8"):
                self.ui.inputE8.setText(str(self.state.data["Paramètres tassement"].get("E8")))
            if self.state.data["Paramètres tassement"].get("PLim8"):
                self.ui.inputPLim8.setText(str(self.state.data["Paramètres tassement"].get("PLim8")))
            
            if self.state.data["Paramètres tassement"].get("E9"):
                self.ui.inputE9.setText(str(self.state.data["Paramètres tassement"].get("E9")))
            if self.state.data["Paramètres tassement"].get("PLim9"):
                self.ui.inputPLim9.setText(str(self.state.data["Paramètres tassement"].get("PLim9")))
            
            if self.state.data["Paramètres tassement"].get("E10"):
                self.ui.inputE10.setText(str(self.state.data["Paramètres tassement"].get("E10")))
            if self.state.data["Paramètres tassement"].get("PLim10"):
                self.ui.inputPLim10.setText(str(self.state.data["Paramètres tassement"].get("PLim10")))
            
            if self.state.data["Paramètres tassement"].get("E11"):
                self.ui.inputE11.setText(str(self.state.data["Paramètres tassement"].get("E11")))
            if self.state.data["Paramètres tassement"].get("PLim11"):
                self.ui.inputPLim11.setText(str(self.state.data["Paramètres tassement"].get("PLim11")))
            
            if self.state.data["Paramètres tassement"].get("E12"):
                self.ui.inputE12.setText(str(self.state.data["Paramètres tassement"].get("E12")))
            if self.state.data["Paramètres tassement"].get("PLim12"):
                self.ui.inputPLim12.setText(str(self.state.data["Paramètres tassement"].get("PLim12")))
            
            if self.state.data["Paramètres tassement"].get("E13"):
                self.ui.inputE13.setText(str(self.state.data["Paramètres tassement"].get("E13")))
            if self.state.data["Paramètres tassement"].get("PLim13"):
                self.ui.inputPLim13.setText(str(self.state.data["Paramètres tassement"].get("PLim13")))
            
            if self.state.data["Paramètres tassement"].get("E14"):
                self.ui.inputE14.setText(str(self.state.data["Paramètres tassement"].get("E14")))
            if self.state.data["Paramètres tassement"].get("PLim14"):
                self.ui.inputPLim14.setText(str(self.state.data["Paramètres tassement"].get("PLim14")))
            
            if self.state.data["Paramètres tassement"].get("E15"):
                self.ui.inputE15.setText(str(self.state.data["Paramètres tassement"].get("E15")))
            if self.state.data["Paramètres tassement"].get("PLim15"):
                self.ui.inputPLim15.setText(str(self.state.data["Paramètres tassement"].get("PLim15")))
            
            if self.state.data["Paramètres tassement"].get("E16"):
                self.ui.inputE16.setText(str(self.state.data["Paramètres tassement"].get("E16")))
            if self.state.data["Paramètres tassement"].get("PLim16"):
                self.ui.inputPLim16.setText(str(self.state.data["Paramètres tassement"].get("PLim16")))
            
        
    def connect_slots(self):
        # Connecter la sélection à une méthode
        self.ui.radioButtonSolHeterogene.toggled.connect(self.update_inputs)
        self.ui.radioButtonSolHomogene.toggled.connect(self.update_inputs)
        self.ui.boutonMiseAJourSchema1.clicked.connect(self.update_plot)
        self.ui.boutonMiseAJourSchema2.clicked.connect(self.update_plot)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
    
    def results(self):
        return {
            "angle_beta_i": float(self.ui.inputBetai.text()) if self.ui.inputBetai.text() else 0,
            "distance_d": float(self.ui.inputDistanced.text()) if self.ui.inputDistanced.text() else 0,
            "type_sol": self.type_sol,
            "Em": float(self.ui.inputEm.text()) if self.ui.inputEm.text() else 0,
            "PLim_eq": float(self.ui.inputPLim_eq.text()) if self.ui.inputPLim_eq.text() else 0,
            "E1": float(self.ui.inputE1.text()) if self.ui.inputE1.text() else 0,
            "PLim1": float(self.ui.inputPLim1.text()) if self.ui.inputPLim1.text() else 0,
            "E2": float(self.ui.inputE2.text()) if self.ui.inputE2.text() else 0,
            "PLim2": float(self.ui.inputPLim2.text()) if self.ui.inputPLim2.text() else 0,
            "E3": float(self.ui.inputE3.text()) if self.ui.inputE3.text() else 0,
            "PLim3": float(self.ui.inputPLim3.text()) if self.ui.inputPLim3.text() else 0,
            "E4": float(self.ui.inputE4.text()) if self.ui.inputE4.text() else 0,
            "PLim4": float(self.ui.inputPLim4.text()) if self.ui.inputPLim4.text() else 0,
            "E5": float(self.ui.inputE5.text()) if self.ui.inputE5.text() else 0,
            "PLim5": float(self.ui.inputPLim5.text()) if self.ui.inputPLim5.text() else 0,
            "E6": float(self.ui.inputE6.text()) if self.ui.inputE6.text() else 0,
            "PLim6": float(self.ui.inputPLim6.text()) if self.ui.inputPLim6.text() else 0,
            "E7": float(self.ui.inputE7.text()) if self.ui.inputE7.text() else 0,
            "PLim7": float(self.ui.inputPLim7.text()) if self.ui.inputPLim7.text() else 0,
            "E8": float(self.ui.inputE8.text()) if self.ui.inputE8.text() else 0,
            "PLim8": float(self.ui.inputPLim8.text()) if self.ui.inputPLim8.text() else 0,
            "E9": float(self.ui.inputE9.text()) if self.ui.inputE9.text() else 0,
            "PLim9": float(self.ui.inputPLim9.text()) if self.ui.inputPLim9.text() else 0,
            "E10": float(self.ui.inputE10.text()) if self.ui.inputE10.text() else 0,
            "PLim10": float(self.ui.inputPLim10.text()) if self.ui.inputPLim10.text() else 0,
            "E11": float(self.ui.inputE11.text()) if self.ui.inputE11.text() else 0,
            "PLim11": float(self.ui.inputPLim11.text()) if self.ui.inputPLim11.text() else 0,
            "E12": float(self.ui.inputE12.text()) if self.ui.inputE12.text() else 0,
            "PLim12": float(self.ui.inputPLim12.text()) if self.ui.inputPLim12.text() else 0,
            "E13": float(self.ui.inputE13.text()) if self.ui.inputE13.text() else 0,
            "PLim13": float(self.ui.inputPLim13.text()) if self.ui.inputPLim13.text() else 0,
            "E14": float(self.ui.inputE14.text()) if self.ui.inputE14.text() else 0,
            "PLim14": float(self.ui.inputPLim14.text()) if self.ui.inputPLim14.text() else 0,
            "E15": float(self.ui.inputE15.text()) if self.ui.inputE15.text() else 0,
            "PLim15": float(self.ui.inputPLim15.text()) if self.ui.inputPLim15.text() else 0,
            "E16": float(self.ui.inputE16.text()) if self.ui.inputE16.text() else 0,
            "PLim16": float(self.ui.inputPLim16.text()) if self.ui.inputPLim16.text() else 0,
            
        }
        
    def validate(self):
        if self.is_new_project:
            self.state.update("Paramètres tassement",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
        self.manager.next()
        
    def end_validate(self):
        if self.is_new_project:
            self.state.update("Paramètres tassement",self.results())
        else:
            self.restart_calcul_aciers()
        self.accept()
        
    def go_previous(self):
        if self.is_new_project:
            self.state.update("Paramètres tassement",self.results())
        else:
            self.restart_calcul_aciers()

        self.accept()
        self.manager.previous()
         
    def closeEvent(self,event):
        if self.is_new_project:
            self.state.update("Paramètres tassement",self.results())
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
            
    def update_inputs(self):
        self.type_sol = "homogene" if self.ui.radioButtonSolHomogene.isChecked() else "heterogene"

        if self.type_sol == "homogene":
            # Deux champs : Em et pLim_eq
            self.ui.scrollAreaSolHeterogene.hide()
            self.ui.scrollAreaSolHomogene.show()

        else:
            self.ui.scrollAreaSolHeterogene.show()
            self.ui.scrollAreaSolHeterogene.setGeometry(QRect(20, 210, 295, 341))
            self.ui.scrollAreaSolHomogene.hide()

        # Mise à jour initiale du graphique
        self.update_plot()

    def update_plot(self):
        # Lecture des dimensions B et D depuis les champs
        try:
            B = float(self.ui.inputB.text())
            D = float(self.ui.inputD.text())
        except ValueError:
            return

        # Nettoyer le graphique précédent
        self.ax.clear()
        if self.ax2:
            self.fig.delaxes(self.ax2)
            self.ax2 = None

        # Dessiner la semelle en haut du sol
        semelle_epaisseur = 0.3
        semelle_top = 0
        semelle_bottom = semelle_top + semelle_epaisseur
        self.ax.fill_between(
            [-B / 2, B / 2], [semelle_top]*2, [semelle_bottom]*2,
            color='gray', edgecolor='black'
        )
        self.ax.text(0, semelle_top + semelle_epaisseur / 2, "Semelle", ha='center', va='center', color='white')

        # Calcul des 16 tranches de sol
        y0 = -B / 2
        y_end = -8 * B
        total_height = y0 - y_end
        tranche_height = total_height / 16

        depths, E_values, p_values = [], [], []

        for i in range(16):
            y_top = y0 - i * tranche_height
            y_bot = y0 - (i + 1) * tranche_height
            y_middle = (y_top + y_bot) / 2
            E_val = 0
            p_val = 0

            self.ax.fill_between([-B / 2, B / 2], y_top, y_bot, color='lightgray', edgecolor='black', alpha=0.3)
            if self.type_sol == "heterogene":
                try:
                    input_Eval = getattr(self.ui,f"inputE{i+1}")
                    input_pval = getattr(self.ui,f"inputPLim{i+1}")
                    E_val = float(input_Eval.text())
                    p_val = float(input_pval.text())
                except ValueError:
                    E_val = p_val = 0
                self.ax.text(B / 2 + 0.2, y_middle, f"E{i+1}={E_val:.1f}", va='center', fontsize=8)
                self.ax.text(B / 2 + 2.2, y_middle, f"pLim={p_val:.1f}", va='center', fontsize=8, color='darkred')
            else:
                try:
                    E_val = float(self.ui.inputEm.text())
                    p_val = float(self.ui.inputPLim_eq.text())
                except ValueError:
                    E_val = p_val = 0
                self.ax.text(B / 2 + 0.2, y_middle, f"E={E_val:.1f} MPa", va='center', fontsize=8)

            depths.append(y_middle)
            E_values.append(E_val)
            p_values.append(p_val)

        # Affichage pour le sol homogène
        if self.type_sol == "homogene":
            try:
                pLim_eq_val = float(self.ui.inputPLim_eq.text())
            except ValueError:
                pLim_eq_val = 0
            self.ax.text(0, y_end - 1, f"pLim_eq = {pLim_eq_val:.2f} MPa", ha='center', va='bottom', fontsize=10, color='blue')

        # Tracer les courbes E et pLim dans un axe secondaire (horizontal)
        self.ax2 = self.ax.twiny()
        self.ax2.plot(E_values, depths, '-o', color='blue', label='E (MPa)')
        self.ax2.plot(p_values, depths, '-s', color='red', label='pLim (MPa)')
        self.ax2.set_xlabel("E, pLim (MPa)")
        self.ax2.invert_yaxis()
        self.ax2.grid(True, linestyle='--', alpha=0.5)
        self.ax2.legend(loc='upper right', fontsize=8)

        # Configuration de l'axe principal
        self.ax.set_xlim(-B, B + 4)
        self.ax.set_ylim(y_end - 2, semelle_bottom + 0.5)
        self.ax.set_xlabel("Largeur (m)")
        self.ax.set_ylabel("Profondeur (m)")
        self.ax.set_title("Sol sous la semelle divisé en 16 tranches")
        self.ax.grid(True)

        # Mise à jour graphique
        self.canvas.draw()
        self.ui.layoutDessin.addWidget(self.canvas, 2) 

    def restart_calcul_aciers(self):         
        if self.type_sol != self.state.data["Paramètres tassement"].get("type_sol") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "homogene" and float(self.ui.inputEm.text()) != self.state.data["Paramètres tassement"].get("Em") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "homogene" and float(self.ui.inputPLim_eq.text()) != self.state.data["Paramètres tassement"].get("PLim_eq") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE1.text()) != self.state.data["Paramètres tassement"].get("E1") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim1.text()) != self.state.data["Paramètres tassement"].get("PLim1") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE2.text()) != self.state.data["Paramètres tassement"].get("E2") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim2.text()) != self.state.data["Paramètres tassement"].get("PLim2") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE3.text()) != self.state.data["Paramètres tassement"].get("E3") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim3.text()) != self.state.data["Paramètres tassement"].get("PLim3") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE4.text()) != self.state.data["Paramètres tassement"].get("E4") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim4.text()) != self.state.data["Paramètres tassement"].get("PLim4") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE5.text()) != self.state.data["Paramètres tassement"].get("E5") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim5.text()) != self.state.data["Paramètres tassement"].get("PLim5") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE6.text()) != self.state.data["Paramètres tassement"].get("E6") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim6.text()) != self.state.data["Paramètres tassement"].get("PLim6") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE7.text()) != self.state.data["Paramètres tassement"].get("E7") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim7.text()) != self.state.data["Paramètres tassement"].get("PLim7") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE8.text()) != self.state.data["Paramètres tassement"].get("E8") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim8.text()) != self.state.data["Paramètres tassement"].get("PLim8") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE9.text()) != self.state.data["Paramètres tassement"].get("E9") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim9.text()) != self.state.data["Paramètres tassement"].get("PLim9") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE10.text()) != self.state.data["Paramètres tassement"].get("E10") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim10.text()) != self.state.data["Paramètres tassement"].get("PLim10") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE11.text()) != self.state.data["Paramètres tassement"].get("E11") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim11.text()) != self.state.data["Paramètres tassement"].get("PLim11") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE12.text()) != self.state.data["Paramètres tassement"].get("E12") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim12.text()) != self.state.data["Paramètres tassement"].get("PLim12") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE13.text()) != self.state.data["Paramètres tassement"].get("E13") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim13.text()) != self.state.data["Paramètres tassement"].get("PLim13") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE14.text()) != self.state.data["Paramètres tassement"].get("E14") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim14.text()) != self.state.data["Paramètres tassement"].get("PLim14") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE15.text()) != self.state.data["Paramètres tassement"].get("E15") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim15.text()) != self.state.data["Paramètres tassement"].get("PLim15") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputE16.text()) != self.state.data["Paramètres tassement"].get("E16") \
            or self.state.data["Paramètres tassement"].get("type_sol") == "heterogene" and float(self.ui.inputPLim16.text()) != self.state.data["Paramètres tassement"].get("PLim16") : 
                self.state.update("Paramètres tassement",self.results())
                QTimer.singleShot(1000, self.manager.parent.calcul_aciers) 
        else: 
            self.state.update("Paramètres tassement",self.results())
            
if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = TassementDialog()
    win.show()
    sys.exit(app.exec())        
