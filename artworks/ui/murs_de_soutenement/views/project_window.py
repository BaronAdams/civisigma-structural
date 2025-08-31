from PySide6.QtWidgets import QMainWindow, QApplication, QWidget, QVBoxLayout, QToolButton, QFrame
from PySide6.QtCore import Qt,QSize
from PySide6.QtGui import QIcon
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.murs_de_soutenement.generated.mainwindow import Ui_MainWindow
from artworks.ui.murs_de_soutenement.views.normes import NormesDialog
from artworks.ui.murs_de_soutenement.views.materiaux import MateriauxDialog
from artworks.ui.murs_de_soutenement.views.geometrie import GeometrieDialog
from artworks.ui.murs_de_soutenement.views.terrains import TerrainsDialog
from artworks.ui.murs_de_soutenement.views.parametres_sismiques import ParametresSismiquesDialog
from artworks.ui.murs_de_soutenement.views.tassement import TassementDialog
from artworks.ui.murs_de_soutenement.views.ferraillage_voiles_mur_T_P import FerraillageVoileMur_T_P_Dialog
from artworks.ui.murs_de_soutenement.views.ferraillage_voile_mur_L import FerraillageVoileMur_L_Dialog
from artworks.ui.murs_de_soutenement.views.ferraillage_voile_murT_contrefort import FerraillageVoileMurT_ContrefortDialog
from artworks.ui.murs_de_soutenement.views.ferraillage_semelles_mur_T_P import FerraillageSemelleMur_T_P_Dialog
from artworks.ui.murs_de_soutenement.views.ferraillage_semelle_mur_L import FerraillageSemelleMur_L_Dialog
from artworks.ui.murs_de_soutenement.views.ferraillage_semelle_murT_contrefort import FerraillageSemelleMur_T_Contrefort_Dialog
from artworks.ui.murs_de_soutenement.views.ferraillage_contrefort import FerraillageContrefortDialog
from artworks.ui.murs_de_soutenement.views.bilans_mur_poids import BilansMurPoidsDialog
from artworks.ui.murs_de_soutenement.views.bilans_mur_L import BilansMurLDialog
from artworks.ui.murs_de_soutenement.views.bilans_mur_T import BilansMurTDialog
from artworks.ui.murs_de_soutenement.views.bilans_mur_T_contrefort import BilansMurTContrefortDialog
from artworks.ui.murs_de_soutenement.views.verifications import VerificationsDialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import mur_soutenement_default_state
from artworks.modules.ouvrages.murs_de_soutenement.calcul_aciers import *
from artworks.modules.ouvrages.murs_de_soutenement.bilan_efforts import *
from artworks.modules.ouvrages.murs_de_soutenement.Verifications_sismique import Verification_sismique
from artworks.modules.ouvrages.murs_de_soutenement.Verifications_sismiques_mur_T_contreforts import verifications_sismiques_mur_T_contrefort
from artworks.modules.ouvrages.murs_de_soutenement.calcul_fleche_t_p_L import calcul_fleche

class DialogSequenceManager:
    def __init__(self, parent):
        self.parent = parent
        self.steps = ["Normes","Matériaux","Géométrie","Terrains","Paramètres tassement","Paramètres sismiques"]
        self.current_index = 0

    def start(self):
        self.open_dialog(self.steps[0])

    def open_dialog(self, step_name):
        if step_name in self.steps:
            self.current_index = self.steps.index(step_name)
            self.parent.reset_action_check(step_name)
            dialog = DialogFactory.create_dialog(name=step_name, state=self.parent.state, manager= self, is_new_project=self.parent.is_new_project)
            dialog.exec()
            if isinstance(dialog,GeometrieDialog):
                self.parent.change_ferraillage_tree()
        else:
            self.parent.reset_action_check(step_name)
            self.parent.change_ferraillage_tree()
            print(f'{step_name} a été cliqué ')
            if step_name in ["Semelle","Voile","Contrefort","Semelle sismique","Voile sismique","Contrefort sismique"]:
                self.parent.show_ferraillage(step_name)
                
            if step_name == "Vérifications":
                self.parent.show_verifications()
                
            if step_name == "Bilans":
                self.parent.show_bilans()
                
            self.parent.change_ferraillage_tree()
            self.parent.reset_action_check(step_name)
            
    def next(self):
        self.current_index += 1
        if self.current_index < len(self.steps):
            self.open_dialog(self.steps[self.current_index])

    def previous(self):
        self.current_index -= 1
        if self.current_index >= 0:
            self.open_dialog(self.steps[self.current_index])

class DialogFactory:
    @staticmethod
    def create_dialog(name, manager,state={
                "Normes": {},
                "Matériaux": {},
                "Géométrie": {},
                "Terrains": {},
                "Paramètres sismiques": {},
                "Paramètres tassement": {},
                "Bilans": {},
                "Vérifications": {}}, is_new_project = True):
        if name == "Normes":
            return NormesDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Matériaux":
            return MateriauxDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Géométrie":
            return GeometrieDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Terrains":
            return TerrainsDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Paramètres sismiques":
            return ParametresSismiquesDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Paramètres tassement":
            return TassementDialog(manager=manager, state=state, is_new_project = is_new_project)

class MurDeSoutenementProjectWindow(QMainWindow):
    def __init__(self, state = mur_soutenement_default_state, is_new_project = True):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        self.state = state
        self.is_new_project = is_new_project
        self.dialog_manager = DialogSequenceManager(self)
        self.rightActions = {}
        self.bilan = {}
        
        # Murs de soutennement
        self.ui.barreLaterale.setFixedWidth(180)
        container = QWidget()
        container.setMinimumWidth(self.ui.barreLaterale.sizeHint().width())
        layout = QVBoxLayout(container)
        layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout.setContentsMargins(5,0,5,0)
        layout.setSpacing(5)
        for action in self.ui.barreLaterale.actions():
            action.setCheckable(True)
            btn = QToolButton()
            btn.setObjectName(action.text())
            btn.setDefaultAction(action)
            btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            btn.setStyleSheet("""
                QToolButton {
                    background: transparent;
                    border: none;
                    text-align: left;
                    width: 100%;
                    padding: 2px 0px;
                }               
                QToolButton:hover{
                    background: #e0e0e0;
                }   
                QToolButton:pressed{
                    background: #d0d0d0;
                }   
                QToolButton:checked {
                    background: #d0d0d0;
                    font-weight:bold;
                }   
                QToolButton:checked:hover{
                    background: #c0c0c0;
                }   
            """)
            if action.text() in ["Voile", "Semelle","Contrefort","Voile_sismique", "Semelle_sismique","Contrefort_sismique"] :
                btn.setObjectName(action.text())
                btn.setStyleSheet("""
                    QToolButton {
                        background: transparent;
                        border: none;
                        text-align: left;
                        width: 100%;
                        padding: 2px 0px;
                        padding-left: 25px;
                    }               
                    QToolButton:hover{
                        background: #e0e0e0;
                    }   
                    QToolButton:pressed{
                        background: #d0d0d0;
                    }   
                    QToolButton:checked {
                        background: #d0d0d0;
                        font-weight:bold;
                    }   
                    QToolButton:checked:hover{
                        background: #c0c0c0;
                    }   
                """)
                
                if action.text in ["Contrefort","Voile_sismique", "Semelle_sismique","Contrefort_sismique"]:
                    btn.hide()
                
            if action.text() == "Bilans":
                separator = QFrame()
                separator.setFrameShape(QFrame.Shape.HLine)
                separator.setFrameShadow(QFrame.Shadow.Sunken)
                layout.addWidget(separator)
            btn.setMinimumWidth(165)
            layout.addWidget(btn)
            self.rightActions[action.text()] = action
            action.triggered.connect(lambda _, n=action.text() : self.dialog_manager.open_dialog(n))
            self.ui.barreLaterale.removeAction(action)
            
        self.ui.barreLaterale.addWidget(container)
        self.show()
        if self.is_new_project:
            self.dialog_manager.start()
        self.is_new_project = False
        self.calcul_aciers()
        
    def change_ferraillage_tree(self):
        boutonSemelle = self.findChild(QToolButton,"Semelle")
        boutonContrefort = self.findChild(QToolButton,"Contrefort")
        boutonVoile = self.findChild(QToolButton,"Voile")
        boutonSemelleSismique = self.findChild(QToolButton,"Semelle_sismique")
        boutonContrefortSismique = self.findChild(QToolButton,"Contrefort_sismique")
        boutonVoileSismique = self.findChild(QToolButton,"Voile_sismique")
        boutonFerraillageSismique = self.findChild(QToolButton,"Ferraillage_sismique")

        icon_semelle = QIcon()            
        icon_voile = QIcon()
        
        if self.state.data["Géométrie"].get("type_mur") == "Mur poids":
            icon_voile.addFile(u"assets/images/icon-voile-P.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            icon_semelle.addFile(u"assets/images/icon-semelle-TPC.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        elif self.state.data["Géométrie"].get("type_mur") == "Mur en L":
            icon_voile.addFile(u"assets/images/icon-voile-L.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            icon_semelle.addFile(u"assets/images/icon-semelle-L.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        elif self.state.data["Géométrie"].get("type_mur") == "Mur en T":
            icon_voile.addFile(u"assets/images/icon-voile-T.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            icon_semelle.addFile(u"assets/images/icon-semelle-TPC.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        elif self.state.data["Géométrie"].get("type_mur") == "Mur en T  avec contrefort":
            icon_voile.addFile(u"assets/images/icon-voile-TC.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            icon_semelle.addFile(u"assets/images/icon-semelle-TPC.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        
        boutonVoile.setIcon(icon_voile)
        boutonSemelle.setIcon(icon_semelle)
        boutonVoileSismique.setIcon(icon_voile)
        boutonSemelleSismique.setIcon(icon_semelle)
        
        if not self.state.data["Paramètres sismiques"].get("pas_de_dimensionnement_sismique"):
            boutonVoileSismique.show()
            boutonSemelleSismique.show()
            boutonFerraillageSismique.show()
        else:
            boutonVoileSismique.hide()
            boutonSemelleSismique.hide()
            boutonFerraillageSismique.hide()
        
        if self.state.data["Géométrie"].get("type_mur") == "Mur en T  avec contrefort":
            boutonContrefort.show()
            if not self.state.data["Paramètres sismiques"].get("pas_de_dimensionnement_sismique"):
                boutonContrefortSismique.show()
        else:
            boutonContrefort.hide()
            boutonContrefortSismique.hide()
    
    def calcul_aciers(self):
            type_mur = self.state.data["Géométrie"]["type_mur"]
            if type_mur == "Mur en T":
                self.bilan = bilan_effort_mur_poids_L_T(
                    L=self.state.data["Géométrie"]["longueur_mur"],
                    Ht=self.state.data["Géométrie"]["hauteur_mur"],
                    Hsv=self.state.data["Terrains"]["profondeur_ancrage_semelle"],
                    He=self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo=self.state.data["Géométrie"]["epaisseur_voile"],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Er=self.state.data["Géométrie"]["epaisseur_voile"],
                    beta=self.state.data["Terrains"]["angle_talus"],
                    phi=self.state.data["Terrains"]["angle_frottement_remblai"],
                    Cu=self.state.data["Terrains"]["cohesion_totale_remblai"],
                    gamma_sol=self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi_f=self.state.data["Terrains"]["angle_frottement_fondation"],
                    Cu_f=self.state.data["Terrains"]["cohesion_totale_fondation"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    CDD=self.state.data["Terrains"]["conditions_drainage_remblai"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    PCB=self.state.data["Terrains"]["prise_en_compte_butee"],
                    d=self.state.data["Paramètres tassement"]["distance_d"],
                    beta_i=self.state.data["Paramètres tassement"]["angle_beta_i"],
                    a1=self.state.data["Terrains"]["autres_parametres_fondation"]["a1"],
                    b1=self.state.data["Terrains"]["autres_parametres_fondation"]["b1"],
                    c1=self.state.data["Terrains"]["autres_parametres_fondation"]["c1"],
                    Kpo=self.state.data["Terrains"]["autres_parametres_fondation"]["kp0"],
                    Kp_max=self.state.data["Terrains"]["autres_parametres_fondation"]["kpmax"],
                    alpha=self.state.data["Terrains"]["autres_parametres_fondation"]["alpha"],
                    pl1= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim1"],
                    pl2= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim2"],
                    pl3= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim3"],
                    pl4= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim4"],
                    pl5= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim5"],
                    pl6= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim6"],
                    pl7= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim7"],
                    pl8= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim8"],
                    pl9= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim9"],
                    pl10= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim10"],
                    pl11= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim11"],
                    pl12= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim12"],
                    pl13= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim13"],
                    pl14= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim14"],
                    pl15= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim15"],
                    pl16= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim16"],
                    E1= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E1"],
                    E2= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E2"],
                    E3= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E3"],
                    E4= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E4"],
                    E5= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E5"],
                    E6= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E6"],
                    E7= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E7"],
                    E8= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E8"],
                    E9= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E9"],
                    E10= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E10"],
                    E11= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E11"],
                    E12= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E12"],
                    E13= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E13"],
                    E14= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E14"],
                    E15= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E15"],
                    E16= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E16"]
                )
                aciers_voile = Calcul_acier_voile_t_p_L(
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    Eo= self.state.data["Géométrie"]["epaisseur_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    phi_prime=self.state.data["Terrains"]["angle_frottement_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"], 
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
                
                resultats_fleche = calcul_fleche(
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    Eo= self.state.data["Géométrie"]["epaisseur_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi_prime= self.state.data["Terrains"]["angle_frottement_remblai"],
                    fck= self.state.data["Matériaux"]["fc28"],
                    p1= self.state.data["Terrains"]["charge_permanente_p1"],
                    p2= self.state.data["Terrains"]["charge_permanente_p2"],
                    q1= self.state.data["Terrains"]["charge_permanente_q1"],
                    q2= self.state.data["Terrains"]["charge_permanente_q2"],
                    dph= self.state.data["Terrains"]["distance_mur_chargement2"]
                )
                
                results_voile = {
                    "A6tp":aciers_voile["As1_u_6"] ,
                    "A6t_min":aciers_voile["As_min_6"] ,
                    "A6ts_hfar":round(max(0.2*aciers_voile["As1_u_6"], 0.1 * aciers_voile["e6"]),2),
                    "A6ts_vfav":round(0.1 * aciers_voile["e6"],2),
                    "A6ts_hfav":round(0.075 * aciers_voile["e6"],2),
                    "A5tp":aciers_voile["As1_u_5"] ,
                    "A5t_min":aciers_voile["As_min_5"] ,
                    "A5ts_hfar":round(max(0.2*aciers_voile["As1_u_5"], 0.1 * aciers_voile["e5"]),2),
                    "A5ts_vfav":round(0.1 * aciers_voile["e5"],2),
                    "A5ts_hfav":round(0.075 * aciers_voile["e5"],2),
                    "A4tp":aciers_voile["As1_u_4"] ,
                    "A4t_min":aciers_voile["As_min_4"] ,
                    "A4ts_hfar":round(max(0.2*aciers_voile["As1_u_4"], 0.1 * aciers_voile["e4"]),2),
                    "A4ts_vfav":round(0.1 * aciers_voile["e4"],2),
                    "A4ts_hfav":round(0.075 * aciers_voile["e4"],2),
                    "A1tp":aciers_voile["As1_u_1"],
                    "A1t_min":aciers_voile["As_min_1"] ,
                    "A1ts_hfar":round(max(0.2*aciers_voile["As1_u_1"], 0.1 * aciers_voile["e1"]),2),
                    "A1ts_vfav":round(0.1 * aciers_voile["e1"],2),
                    "A1ts_hfav":round(0.075 * aciers_voile["e1"],2),
                    'e1':aciers_voile["e1"],
                    'e4':aciers_voile["e4"],
                    'e5':aciers_voile["e5"],
                    'e6':aciers_voile["e6"],
                    "A6rp":None ,
                    "A6rs_hfar":None,
                    "A6rs_vfav":None,
                    "A6rs_hfav":None,
                    "A5rp":None ,
                    "A5rs_hfar":None,
                    "A5rs_vfav":None,
                    "A5rs_hfav":None,
                    "A4rp":None ,
                    "A4rs_hfar":None,
                    "A4rs_vfav":None,
                    "A4rs_hfav":None,
                    "A1rp":None,
                    "A1rs_hfar":None,
                    "A1rs_vfav":None,
                    "A1rs_hfav":None,
                    'sigma_c_adm':aciers_voile["sigma_c_adm"],
                    'sigma_s_adm':aciers_voile["sigma_s_adm"],
                    'sigma_c1':aciers_voile["sigma_c1"],
                    'sigma_s1':aciers_voile["sigma_s1"],
                    'sigma_c4':aciers_voile["sigma_c4"],
                    'sigma_s4':aciers_voile["sigma_s4"],
                    'sigma_c5':aciers_voile["sigma_c5"],
                    'sigma_s5':aciers_voile["sigma_s5"],
                    'sigma_c6':aciers_voile["sigma_c6"],
                    'sigma_s6':aciers_voile["sigma_s6"],
                    'f_adm':resultats_fleche['f_adm'],
                    'f_max':resultats_fleche['f_max'],
                    'M_max':resultats_fleche['M_max'],
                    'V_max':resultats_fleche['V_max']
                }
                self.state.update("Ferraillage",results_voile,"Voile")
                
                efforts_patin = self.bilan['efforts_patin']
                aciers_patin = Calcul_acier_patin(
                    MA_u= efforts_patin['MA_u'],
                    MA_s= efforts_patin['MA_s'],
                    Vd_u= efforts_patin['Vd_u'],
                    Vd_s= efforts_patin['Vd_s'],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lp=self.state.data["Géométrie"]["largeur_semelle"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"],
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
        
                aciers_talon = Calcul_acier_talon(
                    MA_u= efforts_patin['MA_u'],
                    MA_s= efforts_patin['MA_s'],
                    Vd_u= efforts_patin['Vd_u'],
                    Vd_s= efforts_patin['Vd_s'],
                    Ht= self.state.data["Géométrie"]["hauteur_mur"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Eo= self.state.data["Géométrie"]["epaisseur_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"],
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
                results_semelle = {
                    "A2t": aciers_patin['As1_u_2'],
                    "A2t_min": aciers_patin['As_min_2'],
                    "A2r": None ,
                    'e2':aciers_patin["e2"],
                    "A3t": aciers_talon['As1_u_3'],
                    "A3t_min": aciers_talon['As_min_3'],
                    "A3r": None ,
                    'e3':aciers_talon["e3"],
                    'sigma_c2':aciers_patin["sigma_c2"],
                    'sigma_s2':aciers_patin["sigma_s2"],
                    'sigma_c3':aciers_talon["sigma_c3"],
                    'sigma_s3':aciers_talon["sigma_s3"]
                }
                self.state.update("Ferraillage",results_semelle,"Semelle")
                
                resultats_sismiques = Verification_sismique(
                    Kp=self.bilan['resultat_cp']['Kp'],
                    Ple=self.bilan['resultat_cp']['ple_eq'],
                    Ht=self.state.data["Géométrie"]["hauteur_mur"],
                    Hsv=self.state.data["Terrains"]["profondeur_ancrage_semelle"],
                    He=self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo=self.state.data["Géométrie"]["epaisseur_voile"],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Er=self.state.data["Géométrie"]["epaisseur_voile"],
                    beta=self.state.data["Terrains"]["angle_talus"],
                    phi=self.state.data["Terrains"]["angle_frottement_remblai"],
                    phi_f=self.state.data["Terrains"]["angle_frottement_fondation"],
                    Cu_k=self.state.data["Terrains"]["cohesion_totale_remblai"],
                    gamma_sol=self.state.data["Terrains"]["poids_volumique_remblai"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    PCB=self.state.data["Terrains"]["prise_en_compte_butee"],
                    S=self.state.data["Paramètres sismiques"]["parametre_caracteristique_sol"],
                    agr=self.state.data["Paramètres sismiques"]["acceleration_reference"],
                    gamma_I=self.state.data["Paramètres sismiques"]["coefficient_importance"],
                    r=self.state.data["Paramètres sismiques"]["facteur_r"],
                    a_s=self.state.data["Terrains"]["autres_parametres_fondation"]["a"],
                    b_s=self.state.data["Terrains"]["autres_parametres_fondation"]["b"],
                    c=self.state.data["Terrains"]["autres_parametres_fondation"]["c"],
                    d=self.state.data["Terrains"]["autres_parametres_fondation"]["d"],
                    e=self.state.data["Terrains"]["autres_parametres_fondation"]["e"],
                    f=self.state.data["Terrains"]["autres_parametres_fondation"]["f"],
                    m1=self.state.data["Terrains"]["autres_parametres_fondation"]["m"],
                    K=self.state.data["Terrains"]["autres_parametres_fondation"]["k"],
                    K_prime=self.state.data["Terrains"]["autres_parametres_fondation"]["k'"],
                    Ct=self.state.data["Terrains"]["autres_parametres_fondation"]["ct"],
                    Cm=self.state.data["Terrains"]["autres_parametres_fondation"]["cm"],
                    C_prime_M=self.state.data["Terrains"]["autres_parametres_fondation"]["c'm"],
                    beta_sis=self.state.data["Terrains"]["autres_parametres_fondation"]["beta"],
                    gamma_sis=self.state.data["Terrains"]["autres_parametres_fondation"]["gamma_sismique"],
                    gamma_Rd=self.state.data["Terrains"]["autres_parametres_fondation"]["gamma_Rd"]
                )
                verifications_externes = {
                    "capacite_portante_elu": self.bilan['resultat_cp']['VNP_u1'] and self.bilan['resultat_cp']['VNP_u2'],
                    "capacite_portante_els": self.bilan['resultat_cp']['VNP_e'] ,
                    "non_glissement_elu": self.bilan['resultat_gl1']['Condition de non glissement'] and self.bilan['resultat_gl2']['Condition de non glissement'] ,
                    "limite_excentrement_els": self.bilan['resultat_le']['LEels'],
                    "limite_excentrement_elu": self.bilan['resultat_le']['LEelu1'] and self.bilan['resultat_le']['LEelu2'],
                    "renversement_elu": self.bilan['resultat_renv']['VR_u1'] and self.bilan['resultat_renv']['VR_u2'],
                    "renversement_els": self.bilan['resultat_renv']['VR_s'],
                    "tassement_els": self.bilan['res_tassement']['VT_s'],
                    "resultats_sismiques":resultats_sismiques,
                    "glissement_sismique": resultats_sismiques['VNG_sis-'] and resultats_sismiques['VNG_sis+'],
                    "capacite_portante_sismique": resultats_sismiques['VCP_sis-'] and resultats_sismiques['VCP_sis+']
                }
                self.state.update("Vérifications",verifications_externes,"Externes")
                
                verifications_internes = {
                    "contraite_beton_els": aciers_voile["sigma_c1"] < aciers_voile["sigma_c_adm"] and aciers_patin["sigma_c2"] < aciers_voile["sigma_c_adm"] and aciers_talon["sigma_c3"] < aciers_voile["sigma_c_adm"] and  aciers_voile["sigma_c4"] < aciers_voile["sigma_c_adm"] and aciers_voile["sigma_c5"] < aciers_voile["sigma_c_adm"] and  aciers_voile["sigma_c6"] < aciers_voile["sigma_c_adm"] ,
                    "contraite_acier_els":aciers_voile["sigma_s1"] < aciers_voile["sigma_s_adm"] and aciers_patin["sigma_s2"] < aciers_voile["sigma_s_adm"] and aciers_talon["sigma_s3"] < aciers_voile["sigma_s_adm"] and  aciers_voile["sigma_s4"] < aciers_voile["sigma_s_adm"] and aciers_voile["sigma_s5"] < aciers_voile["sigma_s_adm"] and  aciers_voile["sigma_s6"] < aciers_voile["sigma_s_adm"] ,
                    "fleche":resultats_fleche['f_adm'] > resultats_fleche['f_max'] 
                }
                self.state.update("Vérifications",verifications_internes,"Internes")
                
            elif type_mur == "Mur poids":
                self.bilan = bilan_effort_mur_poids_L_T(
                    L=self.state.data["Géométrie"]["longueur_mur"],
                    Ht=self.state.data["Géométrie"]["hauteur_mur"],
                    Hsv=self.state.data["Terrains"]["profondeur_ancrage_semelle"],
                    He=self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo=self.state.data["Géométrie"]["epaisseur_superieure_voile"],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Er=self.state.data["Géométrie"]["epaisseur_inferieure_voile"],
                    beta=self.state.data["Terrains"]["angle_talus"],
                    phi=self.state.data["Terrains"]["angle_frottement_remblai"],
                    Cu=self.state.data["Terrains"]["cohesion_totale_remblai"],
                    phi_f=self.state.data["Terrains"]["angle_frottement_fondation"],
                    Cu_f=self.state.data["Terrains"]["cohesion_totale_fondation"],
                    gamma_sol=self.state.data["Terrains"]["poids_volumique_remblai"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    CDD=self.state.data["Terrains"]["conditions_drainage_remblai"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    PCB=self.state.data["Terrains"]["prise_en_compte_butee"],
                    d=self.state.data["Paramètres tassement"]["distance_d"],
                    beta_i=self.state.data["Paramètres tassement"]["angle_beta_i"],
                    a1=self.state.data["Terrains"]["autres_parametres_fondation"]["a1"],
                    b1=self.state.data["Terrains"]["autres_parametres_fondation"]["b1"],
                    c1=self.state.data["Terrains"]["autres_parametres_fondation"]["c1"],
                    Kpo=self.state.data["Terrains"]["autres_parametres_fondation"]["kp0"],
                    Kp_max=self.state.data["Terrains"]["autres_parametres_fondation"]["kpmax"],
                    alpha=self.state.data["Terrains"]["autres_parametres_fondation"]["alpha"],
                    pl1= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim1"],
                    pl2= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim2"],
                    pl3= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim3"],
                    pl4= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim4"],
                    pl5= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim5"],
                    pl6= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim6"],
                    pl7= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim7"],
                    pl8= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim8"],
                    pl9= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim9"],
                    pl10= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim10"],
                    pl11= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim11"],
                    pl12= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim12"],
                    pl13= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim13"],
                    pl14= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim14"],
                    pl15= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim15"],
                    pl16= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim16"],
                    E1= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E1"],
                    E2= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E2"],
                    E3= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E3"],
                    E4= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E4"],
                    E5= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E5"],
                    E6= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E6"],
                    E7= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E7"],
                    E8= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E8"],
                    E9= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E9"],
                    E10= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E10"],
                    E11= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E11"],
                    E12= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E12"],
                    E13= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E13"],
                    E14= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E14"],
                    E15= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E15"],
                    E16= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E16"],
                    
                )
                aciers_voile = Calcul_acier_voile_t_p_L(
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    Eo= self.state.data["Géométrie"]["epaisseur_superieure_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_inferieure_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    phi_prime=self.state.data["Terrains"]["angle_frottement_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"], 
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
                resultats_fleche = calcul_fleche(
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    Eo= self.state.data["Géométrie"]["epaisseur_superieure_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_inferieure_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi_prime= self.state.data["Terrains"]["angle_frottement_remblai"],
                    fck= self.state.data["Matériaux"]["fc28"],
                    p1= self.state.data["Terrains"]["charge_permanente_p1"],
                    p2= self.state.data["Terrains"]["charge_permanente_p2"],
                    q1= self.state.data["Terrains"]["charge_permanente_q1"],
                    q2= self.state.data["Terrains"]["charge_permanente_q2"],
                    dph= self.state.data["Terrains"]["distance_mur_chargement2"]
                )
                results_voile = {
                    "A6tp":aciers_voile["As1_u_6"] ,
                    "A6t_min":aciers_voile["As_min_6"] ,
                    "A6ts_hfar":round(max(0.2*aciers_voile["As1_u_6"], 0.1 * aciers_voile["e6"]),2),
                    "A6ts_vfav":round(0.1 * aciers_voile["e6"],2),
                    "A6ts_hfav":round(0.075 * aciers_voile["e6"],2),
                    "A5tp":aciers_voile["As1_u_5"] ,
                    "A5t_min":aciers_voile["As_min_5"] ,
                    "A5ts_hfar":round(max(0.2*aciers_voile["As1_u_5"], 0.1 * aciers_voile["e5"]),2),
                    "A5ts_vfav":round(0.1 * aciers_voile["e5"],2),
                    "A5ts_hfav":round(0.075 * aciers_voile["e5"],2),
                    "A4tp":aciers_voile["As1_u_4"] ,
                    "A4t_min":aciers_voile["As_min_4"] ,
                    "A4ts_hfar":round(max(0.2*aciers_voile["As1_u_4"], 0.1 * aciers_voile["e4"]),2),
                    "A4ts_vfav":round(0.1 * aciers_voile["e4"],2),
                    "A4ts_hfav":round(0.075 * aciers_voile["e4"],2),
                    "A1tp":aciers_voile["As1_u_1"],
                    "A1t_min":aciers_voile["As_min_1"] ,
                    "A1ts_hfar":round(max(0.2*aciers_voile["As1_u_1"], 0.1 * aciers_voile["e1"]),2),
                    "A1ts_vfav":round(0.1 * aciers_voile["e1"],2),
                    "A1ts_hfav":round(0.075 * aciers_voile["e1"],2),
                    'e1':aciers_voile["e1"],
                    'e4':aciers_voile["e4"],
                    'e5':aciers_voile["e5"],
                    'e6':aciers_voile["e6"],
                    "A6rp":None ,
                    "A6rs_hfar":None,
                    "A6rs_vfav":None,
                    "A6rs_hfav":None,
                    "A5rp":None ,
                    "A5rs_hfar":None,
                    "A5rs_vfav":None,
                    "A5rs_hfav":None,
                    "A4rp":None ,
                    "A4rs_hfar":None,
                    "A4rs_vfav":None,
                    "A4rs_hfav":None,
                    "A1rp":None,
                    "A1rs_hfar":None,
                    "A1rs_vfav":None,
                    "A1rs_hfav":None,
                    'sigma_c_adm':aciers_voile["sigma_c_adm"],
                    'sigma_s_adm':aciers_voile["sigma_s_adm"],
                    'sigma_c1':aciers_voile["sigma_c1"],
                    'sigma_s1':aciers_voile["sigma_s1"],
                    'sigma_c4':aciers_voile["sigma_c4"],
                    'sigma_s4':aciers_voile["sigma_s4"],
                    'sigma_c5':aciers_voile["sigma_c5"],
                    'sigma_s5':aciers_voile["sigma_s5"],
                    'sigma_c6':aciers_voile["sigma_c6"],
                    'sigma_s6':aciers_voile["sigma_s6"],
                    'f_adm':resultats_fleche['f_adm'],
                    'f_max':resultats_fleche['f_max'],
                    'M_max':resultats_fleche['M_max'],
                    'V_max':resultats_fleche['V_max']
                }
                self.state.update("Ferraillage",results_voile,"Voile")
                
                efforts_patin = self.bilan['efforts_patin']
                aciers_patin = Calcul_acier_patin(
                    MA_u= efforts_patin['MA_u'],
                    MA_s= efforts_patin['MA_s'],
                    Vd_u= efforts_patin['Vd_u'],
                    Vd_s= efforts_patin['Vd_s'],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lp=self.state.data["Géométrie"]["largeur_semelle"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"],
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
        
                aciers_talon = Calcul_acier_talon(
                    MA_u= efforts_patin['MA_u'],
                    MA_s= efforts_patin['MA_s'],
                    Vd_u= efforts_patin['Vd_u'],
                    Vd_s= efforts_patin['Vd_s'],
                    Ht= self.state.data["Géométrie"]["hauteur_mur"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Eo= self.state.data["Géométrie"]["epaisseur_superieure_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_inferieure_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"],
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
                results_semelle = {
                    "A2t": aciers_patin['As1_u_2'],
                    "A2t_min": aciers_patin['As_min_2'],
                    "A2r": None ,
                    'e2':aciers_patin["e2"],
                    "A3t": aciers_talon['As1_u_3'],
                    "A3t_min": aciers_talon['As_min_3'],
                    "A3r": None ,
                    'e3':aciers_talon["e3"],
                    'sigma_c2':aciers_patin["sigma_c2"],
                    'sigma_s2':aciers_patin["sigma_s2"],
                    'sigma_c3':aciers_talon["sigma_c3"],
                    'sigma_s3':aciers_talon["sigma_s3"]
                }
                self.state.update("Ferraillage",results_semelle,"Semelle")
                
                resultats_sismiques = Verification_sismique(
                    Kp=self.bilan['resultat_cp']['Kp'],
                    Ple=self.bilan['resultat_cp']['ple_eq'],
                    Ht=self.state.data["Géométrie"]["hauteur_mur"],
                    Hsv=self.state.data["Terrains"]["profondeur_ancrage_semelle"],
                    He=self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo=self.state.data["Géométrie"]["epaisseur_superieure_voile"],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Er=self.state.data["Géométrie"]["epaisseur_inferieure_voile"],
                    beta=self.state.data["Terrains"]["angle_talus"],
                    phi=self.state.data["Terrains"]["angle_frottement_remblai"],
                    phi_f=self.state.data["Terrains"]["angle_frottement_fondation"],
                    Cu_k=self.state.data["Terrains"]["cohesion_totale_remblai"],
                    gamma_sol=self.state.data["Terrains"]["poids_volumique_remblai"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    PCB=self.state.data["Terrains"]["prise_en_compte_butee"],
                    S=self.state.data["Paramètres sismiques"]["parametre_caracteristique_sol"],
                    agr=self.state.data["Paramètres sismiques"]["acceleration_reference"],
                    gamma_I=self.state.data["Paramètres sismiques"]["coefficient_importance"],
                    r=self.state.data["Paramètres sismiques"]["facteur_r"],
                    a_s=self.state.data["Terrains"]["autres_parametres_fondation"]["a"],
                    b_s=self.state.data["Terrains"]["autres_parametres_fondation"]["b"],
                    c=self.state.data["Terrains"]["autres_parametres_fondation"]["c"],
                    d=self.state.data["Terrains"]["autres_parametres_fondation"]["d"],
                    e=self.state.data["Terrains"]["autres_parametres_fondation"]["e"],
                    f=self.state.data["Terrains"]["autres_parametres_fondation"]["f"],
                    m1=self.state.data["Terrains"]["autres_parametres_fondation"]["m"],
                    K=self.state.data["Terrains"]["autres_parametres_fondation"]["k"],
                    K_prime=self.state.data["Terrains"]["autres_parametres_fondation"]["k'"],
                    Ct=self.state.data["Terrains"]["autres_parametres_fondation"]["ct"],
                    Cm=self.state.data["Terrains"]["autres_parametres_fondation"]["cm"],
                    C_prime_M=self.state.data["Terrains"]["autres_parametres_fondation"]["c'm"],
                    beta_sis=self.state.data["Terrains"]["autres_parametres_fondation"]["beta"],
                    gamma_sis=self.state.data["Terrains"]["autres_parametres_fondation"]["gamma_sismique"],
                    gamma_Rd=self.state.data["Terrains"]["autres_parametres_fondation"]["gamma_Rd"]
                )
                verifications_externes = {
                    "capacite_portante_elu": self.bilan['resultat_cp']['VNP_u1'] and self.bilan['resultat_cp']['VNP_u2'],
                    "capacite_portante_els": self.bilan['resultat_cp']['VNP_e'] ,
                    "non_glissement_elu": self.bilan['resultat_gl1']['Condition de non glissement'] and self.bilan['resultat_gl2']['Condition de non glissement'] ,
                    "limite_excentrement_els": self.bilan['resultat_le']['LEels'],
                    "limite_excentrement_elu": self.bilan['resultat_le']['LEelu1'] and self.bilan['resultat_le']['LEelu2'],
                    "renversement_elu": self.bilan['resultat_renv']['VR_u1'] and self.bilan['resultat_renv']['VR_u2'],
                    "renversement_els": self.bilan['resultat_renv']['VR_s'],
                    "tassement_els": self.bilan['res_tassement']['VT_s'],
                    "glissement_sismique": resultats_sismiques['VNG_sis-'] and resultats_sismiques['VNG_sis+'],
                    "capacite_portante_sismique": resultats_sismiques['VCP_sis-'] and resultats_sismiques['VCP_sis+'],
                    "resultats_sismiques":resultats_sismiques
                }
                self.state.update("Vérifications",verifications_externes,"Externes")
                
                verifications_internes = {
                    "contraite_beton_els": aciers_voile["sigma_c1"] < aciers_voile["sigma_c_adm"] and aciers_patin["sigma_c2"] < aciers_voile["sigma_c_adm"] and aciers_talon["sigma_c3"] < aciers_voile["sigma_c_adm"] and  aciers_voile["sigma_c4"] < aciers_voile["sigma_c_adm"] and aciers_voile["sigma_c5"] < aciers_voile["sigma_c_adm"] and  aciers_voile["sigma_c6"] < aciers_voile["sigma_c_adm"] ,
                    "contraite_acier_els":aciers_voile["sigma_s1"] < aciers_voile["sigma_s_adm"] and aciers_patin["sigma_s2"] < aciers_voile["sigma_s_adm"] and aciers_talon["sigma_s3"] < aciers_voile["sigma_s_adm"] and  aciers_voile["sigma_s4"] < aciers_voile["sigma_s_adm"] and aciers_voile["sigma_s5"] < aciers_voile["sigma_s_adm"] and  aciers_voile["sigma_s6"] < aciers_voile["sigma_s_adm"] ,
                    "fleche":resultats_fleche['f_adm'] > resultats_fleche['f_max'] 
                }
                self.state.update("Vérifications",verifications_internes,"Internes")
            
            elif type_mur == "Mur en L":
                self.bilan = bilan_effort_mur_poids_L_T(
                    L=self.state.data["Géométrie"]["longueur_mur"],
                    Ht=self.state.data["Géométrie"]["hauteur_mur"],
                    Hsv=self.state.data["Terrains"]["profondeur_ancrage_semelle"],
                    He=self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo=self.state.data["Géométrie"]["epaisseur_voile"],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Er=self.state.data["Géométrie"]["epaisseur_voile"],
                    beta=self.state.data["Terrains"]["angle_talus"],
                    phi=self.state.data["Terrains"]["angle_frottement_remblai"],
                    Cu=self.state.data["Terrains"]["cohesion_totale_remblai"],
                    phi_f=self.state.data["Terrains"]["angle_frottement_fondation"],
                    Cu_f=self.state.data["Terrains"]["cohesion_totale_fondation"],
                    gamma_sol=self.state.data["Terrains"]["poids_volumique_remblai"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    CDD=self.state.data["Terrains"]["conditions_drainage_remblai"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    PCB=self.state.data["Terrains"]["prise_en_compte_butee"],
                    d=self.state.data["Paramètres tassement"]["distance_d"],
                    beta_i=self.state.data["Paramètres tassement"]["angle_beta_i"],
                    a1=self.state.data["Terrains"]["autres_parametres_fondation"]["a1"],
                    b1=self.state.data["Terrains"]["autres_parametres_fondation"]["b1"],
                    c1=self.state.data["Terrains"]["autres_parametres_fondation"]["c1"],
                    Kpo=self.state.data["Terrains"]["autres_parametres_fondation"]["kp0"],
                    Kp_max=self.state.data["Terrains"]["autres_parametres_fondation"]["kpmax"],
                    alpha=self.state.data["Terrains"]["autres_parametres_fondation"]["alpha"],
                    pl1= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim1"],
                    pl2= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim2"],
                    pl3= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim3"],
                    pl4= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim4"],
                    pl5= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim5"],
                    pl6= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim6"],
                    pl7= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim7"],
                    pl8= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim8"],
                    pl9= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim9"],
                    pl10= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim10"],
                    pl11= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim11"],
                    pl12= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim12"],
                    pl13= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim13"],
                    pl14= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim14"],
                    pl15= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim15"],
                    pl16= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim16"],
                    E1= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E1"],
                    E2= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E2"],
                    E3= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E3"],
                    E4= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E4"],
                    E5= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E5"],
                    E6= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E6"],
                    E7= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E7"],
                    E8= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E8"],
                    E9= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E9"],
                    E10= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E10"],
                    E11= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E11"],
                    E12= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E12"],
                    E13= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E13"],
                    E14= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E14"],
                    E15= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E15"],
                    E16= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E16"],   
                )
                aciers_voile = Calcul_acier_voile_t_p_L(
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    Eo= self.state.data["Géométrie"]["epaisseur_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    phi_prime=self.state.data["Terrains"]["angle_frottement_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"], 
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
                
                resultats_fleche = calcul_fleche(
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    Eo= self.state.data["Géométrie"]["epaisseur_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi_prime= self.state.data["Terrains"]["angle_frottement_remblai"],
                    fck= self.state.data["Matériaux"]["fc28"],
                    p1= self.state.data["Terrains"]["charge_permanente_p1"],
                    p2= self.state.data["Terrains"]["charge_permanente_p2"],
                    q1= self.state.data["Terrains"]["charge_permanente_q1"],
                    q2= self.state.data["Terrains"]["charge_permanente_q2"],
                    dph= self.state.data["Terrains"]["distance_mur_chargement2"]
                )
                results_voile = {
                    "A5tp":aciers_voile["As1_u_6"] ,
                    "A5t_min":aciers_voile["As_min_6"] ,
                    "A5ts_hfar":round(max(0.2*aciers_voile["As1_u_6"], 0.1 * aciers_voile["e6"]),2),
                    "A5ts_vfav":round(0.1 * aciers_voile["e6"],2),
                    "A5ts_hfav":round(0.075 * aciers_voile["e6"],2),
                    "A4tp":aciers_voile["As1_u_5"] ,
                    "A4t_min":aciers_voile["As_min_5"] ,
                    "A4ts_hfar":round(max(0.2*aciers_voile["As1_u_5"], 0.1 * aciers_voile["e5"]),2),
                    "A4ts_vfav":round(0.1 * aciers_voile["e5"],2),
                    "A4ts_hfav":round(0.075 * aciers_voile["e5"],2),
                    "A3tp":aciers_voile["As1_u_4"] ,
                    "A3t_min":aciers_voile["As_min_4"] ,
                    "A3ts_hfar":round(max(0.2*aciers_voile["As1_u_4"], 0.1 * aciers_voile["e4"]),2),
                    "A3ts_vfav":round(0.1 * aciers_voile["e4"],2),
                    "A3ts_hfav":round(0.075 * aciers_voile["e4"],2),
                    "A1tp":aciers_voile["As1_u_1"],
                    "A1t_min":aciers_voile["As_min_1"] ,
                    "A1ts_hfar":round(max(0.2*aciers_voile["As1_u_1"], 0.1 * aciers_voile["e1"]),2),
                    "A1ts_vfav":round(0.1 * aciers_voile["e1"],2),
                    "A1ts_hfav":round(0.075 * aciers_voile["e1"],2),
                    'e1':aciers_voile["e1"],
                    'e3':aciers_voile["e4"],
                    'e4':aciers_voile["e5"],
                    'e5':aciers_voile["e6"],
                    "A5rp":None ,
                    "A5rs_hfar":None,
                    "A5rs_vfav":None,
                    "A5rs_hfav":None,
                    "A4rp":None ,
                    "A4rs_hfar":None,
                    "A4rs_vfav":None,
                    "A4rs_hfav":None,
                    "A3rp":None ,
                    "A3rs_hfar":None,
                    "A3rs_vfav":None,
                    "A3rs_hfav":None,
                    "A1rp":None,
                    "A1rs_hfar":None,
                    "A1rs_vfav":None,
                    "A1rs_hfav":None,
                    'sigma_c_adm':aciers_voile["sigma_c_adm"],
                    'sigma_s_adm':aciers_voile["sigma_s_adm"],
                    'sigma_c1':aciers_voile["sigma_c1"],
                    'sigma_s1':aciers_voile["sigma_s1"],
                    'sigma_c3':aciers_voile["sigma_c4"],
                    'sigma_s3':aciers_voile["sigma_s4"],
                    'sigma_c4':aciers_voile["sigma_c5"],
                    'sigma_s4':aciers_voile["sigma_s5"],
                    'sigma_c5':aciers_voile["sigma_c6"],
                    'sigma_s5':aciers_voile["sigma_s6"],
                    'f_adm':resultats_fleche['f_adm'],
                    'f_max':resultats_fleche['f_max'],
                    'M_max':resultats_fleche['M_max'],
                    'V_max':resultats_fleche['V_max']
                }
                self.state.update("Ferraillage",results_voile,"Voile")
                
                aciers_talon = Calcul_acier_talon(
                    MA_u= efforts_patin['MA_u'],
                    MA_s= efforts_patin['MA_s'],
                    Vd_u= efforts_patin['Vd_u'],
                    Vd_s= efforts_patin['Vd_s'],
                    Ht= self.state.data["Géométrie"]["hauteur_mur"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Eo= self.state.data["Géométrie"]["epaisseur_voile"],
                    Er= self.state.data["Géométrie"]["epaisseur_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"],
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
                results_semelle = {
                    "A2t": aciers_talon['As1_u_3'],
                    "A2t_min": aciers_talon['As_min_3'],
                    "A2r": None ,
                    'e2':aciers_talon["e3"],
                    'sigma_c2':aciers_talon["sigma_c3"],
                    'sigma_s2':aciers_talon["sigma_s3"]
                }
                self.state.update("Ferraillage",results_semelle,"Semelle")
                
                resultats_sismiques = Verification_sismique(
                    Kp=self.bilan['resultat_cp']['Kp'],
                    Ple=self.bilan['resultat_cp']['ple_eq'],
                    Ht=self.state.data["Géométrie"]["hauteur_mur"],
                    Hsv=self.state.data["Terrains"]["profondeur_ancrage_semelle"],
                    He=self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo=self.state.data["Géométrie"]["epaisseur_voile"],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Er=self.state.data["Géométrie"]["epaisseur_voile"],
                    beta=self.state.data["Terrains"]["angle_talus"],
                    phi=self.state.data["Terrains"]["angle_frottement_remblai"],
                    phi_f=self.state.data["Terrains"]["angle_frottement_fondation"],
                    Cu_k=self.state.data["Terrains"]["cohesion_totale_remblai"],
                    gamma_sol=self.state.data["Terrains"]["poids_volumique_remblai"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    PCB=self.state.data["Terrains"]["prise_en_compte_butee"],
                    S=self.state.data["Paramètres sismiques"]["parametre_caracteristique_sol"],
                    agr=self.state.data["Paramètres sismiques"]["acceleration_reference"],
                    gamma_I=self.state.data["Paramètres sismiques"]["coefficient_importance"],
                    r=self.state.data["Paramètres sismiques"]["facteur_r"],
                    a_s=self.state.data["Terrains"]["autres_parametres_fondation"]["a"],
                    b_s=self.state.data["Terrains"]["autres_parametres_fondation"]["b"],
                    c=self.state.data["Terrains"]["autres_parametres_fondation"]["c"],
                    d=self.state.data["Terrains"]["autres_parametres_fondation"]["d"],
                    e=self.state.data["Terrains"]["autres_parametres_fondation"]["e"],
                    f=self.state.data["Terrains"]["autres_parametres_fondation"]["f"],
                    m1=self.state.data["Terrains"]["autres_parametres_fondation"]["m"],
                    K=self.state.data["Terrains"]["autres_parametres_fondation"]["k"],
                    K_prime=self.state.data["Terrains"]["autres_parametres_fondation"]["k'"],
                    Ct=self.state.data["Terrains"]["autres_parametres_fondation"]["ct"],
                    Cm=self.state.data["Terrains"]["autres_parametres_fondation"]["cm"],
                    C_prime_M=self.state.data["Terrains"]["autres_parametres_fondation"]["c'm"],
                    beta_sis=self.state.data["Terrains"]["autres_parametres_fondation"]["beta"],
                    gamma_sis=self.state.data["Terrains"]["autres_parametres_fondation"]["gamma_sismique"],
                    gamma_Rd=self.state.data["Terrains"]["autres_parametres_fondation"]["gamma_Rd"]
                )
                verifications_externes = {
                    "capacite_portante_elu": self.bilan['resultat_cp']['VNP_u1'] and self.bilan['resultat_cp']['VNP_u2'],
                    "capacite_portante_els": self.bilan['resultat_cp']['VNP_e'] ,
                    "non_glissement_elu": self.bilan['resultat_gl1']['Condition de non glissement'] and self.bilan['resultat_gl2']['Condition de non glissement'] ,
                    "limite_excentrement_els": self.bilan['resultat_le']['LEels'],
                    "limite_excentrement_elu": self.bilan['resultat_le']['LEelu1'] and self.bilan['resultat_le']['LEelu2'],
                    "renversement_elu": self.bilan['resultat_renv']['VR_u1'] and self.bilan['resultat_renv']['VR_u2'],
                    "renversement_els": self.bilan['resultat_renv']['VR_s'],
                    "tassement_els": self.bilan['res_tassement']['VT_s'],
                    "glissement_sismique": resultats_sismiques['VNG_sis-'] and resultats_sismiques['VNG_sis+'],
                    "capacite_portante_sismique": resultats_sismiques['VCP_sis-'] and resultats_sismiques['VCP_sis+'],
                    "resultats_sismiques":resultats_sismiques
                }
                self.state.update("Vérifications",verifications_externes,"Externes")
                
                
                verifications_internes = {
                    "contraite_beton_els": aciers_voile["sigma_c1"] < aciers_voile["sigma_c_adm"] and aciers_talon["sigma_c3"] < aciers_voile["sigma_c_adm"] and  aciers_voile["sigma_c4"] < aciers_voile["sigma_c_adm"] and aciers_voile["sigma_c5"] < aciers_voile["sigma_c_adm"] and  aciers_voile["sigma_c6"] < aciers_voile["sigma_c_adm"] ,
                    "contraite_acier_els":aciers_voile["sigma_s1"] < aciers_voile["sigma_s_adm"] and aciers_talon["sigma_s3"] < aciers_voile["sigma_s_adm"] and  aciers_voile["sigma_s4"] < aciers_voile["sigma_s_adm"] and aciers_voile["sigma_s5"] < aciers_voile["sigma_s_adm"] and  aciers_voile["sigma_s6"] < aciers_voile["sigma_s_adm"] ,
                    "fleche":resultats_fleche['f_adm'] > resultats_fleche['f_max'] 
                }
                self.state.update("Vérifications",verifications_internes,"Internes")
                
            elif type_mur == "Mur en T  avec contrefort":
                self.bilan = bilan_effort_mur_t_contrefort(
                    Ec=self.state.data["Géométrie"]["epaisseur_contrefort"],
                    dc=self.state.data["Géométrie"]["distance_axe_contrefort"],
                    L=self.state.data["Géométrie"]["longueur_mur"],
                    Ht=self.state.data["Géométrie"]["hauteur_mur"],
                    Hsv=self.state.data["Terrains"]["profondeur_ancrage_semelle"],
                    He=self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo=self.state.data["Géométrie"]["epaisseur_voile"],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    beta=self.state.data["Terrains"]["angle_talus"],
                    phi=self.state.data["Terrains"]["angle_frottement_remblai"],
                    Cu=self.state.data["Terrains"]["cohesion_totale_remblai"],
                    phi_f=self.state.data["Terrains"]["angle_frottement_fondation"],
                    Cu_f=self.state.data["Terrains"]["cohesion_totale_fondation"],
                    gamma_sol=self.state.data["Terrains"]["poids_volumique_remblai"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    CDD=self.state.data["Terrains"]["conditions_drainage_remblai"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    PCB=self.state.data["Terrains"]["prise_en_compte_butee"],
                    d=self.state.data["Paramètres tassement"]["distance_d"],
                    beta_i=self.state.data["Paramètres tassement"]["angle_beta_i"],
                    a1=self.state.data["Terrains"]["autres_parametres_fondation"]["a1"],
                    b1=self.state.data["Terrains"]["autres_parametres_fondation"]["b1"],
                    c1=self.state.data["Terrains"]["autres_parametres_fondation"]["c1"],
                    Kpo=self.state.data["Terrains"]["autres_parametres_fondation"]["kp0"],
                    Kp_max=self.state.data["Terrains"]["autres_parametres_fondation"]["kpmax"],
                    alpha=self.state.data["Terrains"]["autres_parametres_fondation"]["alpha"],
                    pl1= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim1"],
                    pl2= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim2"],
                    pl3= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim3"],
                    pl4= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim4"],
                    pl5= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim5"],
                    pl6= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim6"],
                    pl7= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim7"],
                    pl8= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim8"],
                    pl9= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim9"],
                    pl10= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim10"],
                    pl11= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim11"],
                    pl12= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim12"],
                    pl13= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim13"],
                    pl14= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim14"],
                    pl15= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim15"],
                    pl16= self.state.data["Paramètres tassement"]["PLim_eq"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["PLim16"],
                    E1= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E1"],
                    E2= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E2"],
                    E3= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E3"],
                    E4= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E4"],
                    E5= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E5"],
                    E6= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E6"],
                    E7= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E7"],
                    E8= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E8"],
                    E9= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E9"],
                    E10= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E10"],
                    E11= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E11"],
                    E12= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E12"],
                    E13= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E13"],
                    E14= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E14"],
                    E15= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E15"],
                    E16= self.state.data["Paramètres tassement"]["Em"] if self.state.data["Paramètres tassement"]["type_sol"] == "homogene" else self.state.data["Paramètres tassement"]["E16"]
                )
                aciers_voile = Calcul_acier_voile_contrefort(
                    l=self.state.data["Géométrie"]["distance_axe_contrefort"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"],
                    Eo= self.state.data["Géométrie"]["epaisseur_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    phi_prime=self.state.data["Terrains"]["angle_frottement_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"], 
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    CDR = self.state.data["Matériaux"]["conditions_de_realisation"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
                
                results_voile = {
                    "A6tp_travee":aciers_voile["As1_u_6_t"] ,
                    "A6tp_appuis":aciers_voile["As1_u_6_a"] ,
                    "A6t_min_appuis":aciers_voile["As_min_6_a"] ,
                    "A6t_min_travee":aciers_voile["As_min_6_t"] ,
                    "A6ts_travee":aciers_voile["As2_6_t"] ,
                    "A6ts_appuis":aciers_voile["As2_6_a"] ,
                    "A5tp_travee":aciers_voile["As1_u_5_t"] ,
                    "A5tp_appuis":aciers_voile["As1_u_5_a"] ,
                    "A5t_min_appuis":aciers_voile["As_min_5_a"] ,
                    "A5t_min_travee":aciers_voile["As_min_5_t"] ,
                    "A5ts_travee":aciers_voile["As2_5_t"] ,
                    "A5ts_appuis":aciers_voile["As2_5_a"] ,
                    "A4tp_travee":aciers_voile["As1_u_4_t"] ,
                    "A4tp_appuis":aciers_voile["As1_u_4_a"] ,
                    "A4t_min_appuis":aciers_voile["As_min_4_a"] ,
                    "A4t_min_travee":aciers_voile["As_min_4_t"] ,
                    "A4ts_travee":aciers_voile["As2_4_t"] ,
                    "A4ts_appuis":aciers_voile["As2_4_a"] ,
                    "A1tp_travee":aciers_voile["As1_u_1_t"] ,
                    "A1tp_appuis":aciers_voile["As1_u_1_a"] ,
                    "A1t_min_appuis":aciers_voile["As_min_1_a"] ,
                    "A1t_min_travee":aciers_voile["As_min_1_t"] ,
                    "A1ts_travee":aciers_voile["As2_1_t"] ,
                    "A1ts_appuis":aciers_voile["As2_1_a"] ,
                    'e1':aciers_voile["e1"],
                    'e4':aciers_voile["e4"],
                    'e5':aciers_voile["e5"],
                    'e6':aciers_voile["e6"],
                    "A6rp_travee":None ,
                    "A6rp_appuis":None ,
                    "A6rs_travee":None ,
                    "A6rs_appuis":None ,
                    "A5rp_travee":None ,
                    "A5rp_appuis":None ,
                    "A5rs_travee":None ,
                    "A5rs_appuis":None ,
                    "A4rp_travee":None ,
                    "A4rp_appuis":None ,
                    "A4rs_travee":None ,
                    "A4rs_appuis":None ,
                    "A1rp_travee":None ,
                    "A1rp_appuis":None ,
                    "A1rs_travee":None ,
                    "A1rs_appuis":None ,
                    'f_adm':aciers_voile['f_adm'],
                    'f_max':aciers_voile['f_max']
                }
                self.state.update("Ferraillage",results_voile,"Voile")
                
                efforts_patin = self.bilan['efforts_patin']
                aciers_patin = Calcul_acier_patin(
                    MA_u= efforts_patin['MA_u'],
                    MA_s= efforts_patin['MA_s'],
                    Vd_u= efforts_patin['Vd_u'],
                    Vd_s= efforts_patin['Vd_s'],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lp=self.state.data["Géométrie"]["largeur_semelle"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"],
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
        
                aciers_talon = Calcul_acier_talon_contrefort(
                    MA_u= efforts_patin['MA_u'],
                    MA_s= efforts_patin['MA_s'],
                    Vd_u= efforts_patin['Vd_u'],
                    Vd_s= efforts_patin['Vd_s'],
                    l= self.state.data["Géométrie"]["distance_axe_contrefort"],
                    Ht= self.state.data["Géométrie"]["hauteur_mur"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"] - self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo= self.state.data["Géométrie"]["epaisseur_voile"],
                    Es= self.state.data["Géométrie"]["epaisseur_semelle"],
                    phi_prime=self.state.data["Terrains"]["angle_frottement_remblai"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    CDR= self.state.data["Matériaux"]["conditions_de_realisation"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
        
                results_semelle = {
                    "A2t": aciers_patin['As1_u_2'],
                    "A2t_min": aciers_patin['As_min_2'],
                    "A2r": None ,
                    "A3tp_travee":aciers_talon['As1_u_3_t'],
                    "A3ts_travee":aciers_talon['As2_3_t'],
                    "A3rp_travee": None,
                    "A3rs_travee": None,
                    "A3t_min_travee":aciers_talon['As_min_3_t'],
                    "A3tp_appuis":aciers_talon['As1_u_3_a'],
                    "A3ts_appuis":aciers_talon['As2_3_a'],
                    "A3rp_appuis": None,
                    "A3rs_appuis": None,
                    "A3t_min_appuis":aciers_talon['As_min_3_a'],
                    'e3':aciers_talon["e3"],
                    'sigma_c2':aciers_patin["sigma_c2"],
                    'sigma_s2':aciers_patin["sigma_s2"],
                    'sigma_c3':aciers_talon["sigma_c3"],
                    'sigma_s3':aciers_talon["sigma_s3"]
                }
                self.state.update("Ferraillage",results_semelle,"Semelle")

                resultats_sismiques = verifications_sismiques_mur_T_contrefort(
                    Ec = self.state.data["Géométrie"]["epaisseur_contrefort"],
                    dc = self.state.data["Géométrie"]["distance_axe_contrefort"],
                    Kp=self.bilan['resultat_cp']['Kp'],
                    Ple=self.bilan['resultat_cp']['ple_eq'],
                    Ht=self.state.data["Géométrie"]["hauteur_mur"],
                    Hsv=self.state.data["Terrains"]["profondeur_ancrage_semelle"],
                    He=self.state.data["Terrains"]["hauteur_nappe_eau"],
                    Ls=self.state.data["Géométrie"]["largeur_semelle"],
                    Lt=self.state.data["Géométrie"]["largeur_talon"],
                    Eo=self.state.data["Géométrie"]["epaisseur_voile"],
                    Es=self.state.data["Géométrie"]["epaisseur_semelle"],
                    Er=self.state.data["Géométrie"]["epaisseur_voile"],
                    beta=self.state.data["Terrains"]["angle_talus"],
                    phi=self.state.data["Terrains"]["angle_frottement_remblai"],
                    phi_f=self.state.data["Terrains"]["angle_frottement_fondation"],
                    Cu_k=self.state.data["Terrains"]["cohesion_totale_remblai"],
                    gamma_sol=self.state.data["Terrains"]["poids_volumique_remblai"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    q=self.state.data["Terrains"]["charge_permanente_q"],
                    p=self.state.data["Terrains"]["charge_permanente_p"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    PCB=self.state.data["Terrains"]["prise_en_compte_butee"],
                    S=self.state.data["Paramètres sismiques"]["parametre_caracteristique_sol"],
                    agr=self.state.data["Paramètres sismiques"]["acceleration_reference"],
                    gamma_I=self.state.data["Paramètres sismiques"]["coefficient_importance"],
                    r=self.state.data["Paramètres sismiques"]["facteur_r"],
                    a_s=self.state.data["Terrains"]["autres_parametres_fondation"]["a"],
                    b_s=self.state.data["Terrains"]["autres_parametres_fondation"]["b"],
                    c=self.state.data["Terrains"]["autres_parametres_fondation"]["c"],
                    d=self.state.data["Terrains"]["autres_parametres_fondation"]["d"],
                    e=self.state.data["Terrains"]["autres_parametres_fondation"]["e"],
                    f=self.state.data["Terrains"]["autres_parametres_fondation"]["f"],
                    m1=self.state.data["Terrains"]["autres_parametres_fondation"]["m"],
                    K=self.state.data["Terrains"]["autres_parametres_fondation"]["k"],
                    K_prime=self.state.data["Terrains"]["autres_parametres_fondation"]["k'"],
                    Ct=self.state.data["Terrains"]["autres_parametres_fondation"]["ct"],
                    Cm=self.state.data["Terrains"]["autres_parametres_fondation"]["cm"],
                    C_prime_M=self.state.data["Terrains"]["autres_parametres_fondation"]["c'm"],
                    beta_sis=self.state.data["Terrains"]["autres_parametres_fondation"]["beta"],
                    gamma_sis=self.state.data["Terrains"]["autres_parametres_fondation"]["gamma_sismique"],
                    gamma_Rd=self.state.data["Terrains"]["autres_parametres_fondation"]["gamma_Rd"]
                )
                
                verifications_externes = {
                    "capacite_portante_elu": self.bilan['resultat_cp']['VNP_u1'] and self.bilan['resultat_cp']['VNP_u2'],
                    "capacite_portante_els": self.bilan['resultat_cp']['VNP_e'] ,
                    "non_glissement_elu": self.bilan['resultat_gl1']['Condition de non glissement'] and self.bilan['resultat_gl2']['Condition de non glissement'] ,
                    "limite_excentrement_els": self.bilan['resultat_le']['LEels'],
                    "limite_excentrement_elu": self.bilan['resultat_le']['LEelu1'] and self.bilan['resultat_le']['LEelu2'],
                    "renversement_elu": self.bilan['resultat_renv']['VR_u1'] and self.bilan['resultat_renv']['VR_u2'],
                    "renversement_els": self.bilan['resultat_renv']['VR_s'],
                    "tassement_els": self.bilan['res_tassement']['VT_s'],
                    "glissement_sismique": resultats_sismiques['VNG_sis-'] and resultats_sismiques['VNG_sis+'],
                    "capacite_portante_sismique": resultats_sismiques['VCP_sis-'] and resultats_sismiques['VCP_sis+'],
                    "resultats_sismiques":resultats_sismiques
                }
                self.state.update("Vérifications",verifications_externes,"Externes")
            
                aciers_contrefort = Calcul_acier_contrefort(
                    l=self.state.data["Géométrie"]["distance_axe_contrefort"],
                    Ec=self.state.data["Géométrie"]["epaisseur_contrefort"],
                    CDR=self.state.data["Matériaux"]["conditions_de_realisation"],
                    Ht= self.state.data["Géométrie"]["hauteur_mur"],
                    Hv= self.state.data["Géométrie"]["hauteur_mur"]- self.state.data["Géométrie"]["epaisseur_semelle"],
                    He= self.state.data["Terrains"]["hauteur_nappe_eau"],
                    beta= self.state.data["Terrains"]["angle_talus"],
                    gamma_sol= self.state.data["Terrains"]["poids_volumique_remblai"],
                    phi=self.state.data["Matériaux"]["diametre_barre"],
                    phi_prime=self.state.data["Terrains"]["angle_frottement_remblai"],
                    fck=self.state.data["Matériaux"]["fc28"],
                    fyk=self.state.data["Matériaux"]["contrainte_acier"], 
                    ductilite= self.state.data["Matériaux"]["classe_ductilite"],
                    C= self.state.data["Matériaux"]["c_nom"],
                    p1=self.state.data["Terrains"]["charge_permanente_p1"],
                    p2=self.state.data["Terrains"]["charge_permanente_p2"],
                    q1=self.state.data["Terrains"]["charge_permanente_q1"],
                    q2=self.state.data["Terrains"]["charge_permanente_q2"],
                    dph=self.state.data["Terrains"]["distance_mur_chargement2"],
                    MF= self.state.data["Matériaux"]["fissuration"]
                )
                results_contrefort = {
                    "A7tp":aciers_contrefort['As1_u_2'],
                    "A7rp":None,
                    "A7ts":aciers_contrefort['As2_2'],
                    "A7rs":None,
                    'e7':aciers_contrefort['e7'],
                    "A7t_min":aciers_contrefort['As_min_2'],
                    "sigma_c7":aciers_contrefort["sigma_c7"],
                    "sigma_s7":aciers_contrefort["sigma_s7"]
                }
                self.state.update("Ferraillage",results_contrefort,"Contrefort")
            
                verifications_internes = {
                    "contraite_beton_els": aciers_voile["sigma_c1"] < aciers_voile["sigma_c_adm"] and aciers_patin["sigma_c2"] < aciers_voile["sigma_c_adm"] and aciers_talon["sigma_c3"] < aciers_voile["sigma_c_adm"] and  aciers_voile["sigma_c4"] < aciers_voile["sigma_c_adm"] and aciers_voile["sigma_c5"] < aciers_voile["sigma_c_adm"] and  aciers_voile["sigma_c6"] < aciers_voile["sigma_c_adm"] and aciers_contrefort["sigma_c7"] < aciers_voile["sigma_c_adm"],
                    "contraite_acier_els":aciers_voile["sigma_s1"] < aciers_voile["sigma_s_adm"] and aciers_patin["sigma_s2"] < aciers_voile["sigma_s_adm"] and aciers_talon["sigma_s3"] < aciers_voile["sigma_s_adm"] and  aciers_voile["sigma_s4"] < aciers_voile["sigma_s_adm"] and aciers_voile["sigma_s5"] < aciers_voile["sigma_s_adm"] and  aciers_voile["sigma_s6"] < aciers_voile["sigma_s_adm"] and aciers_contrefort["sigma_s7"] < aciers_voile["sigma_s_adm"],
                    "fleche": results_voile['f_adm'] > results_voile['f_max'] 
                }
                self.state.update("Vérifications",verifications_internes,"Internes")
                
                
            self.state.update("Bilans",self.bilan)   
        
    def show_ferraillage(self,name):
        dialog = None
        if name == "Voile":
            if self.state.data["Géométrie"].get("type_mur") in ["Mur poids","Mur en T"] :
                dialog = FerraillageVoileMur_T_P_Dialog(self.dialog_manager,self.state,self.is_new_project)
            if self.state.data["Géométrie"].get("type_mur") in ["Mur en L"] :
                dialog = FerraillageVoileMur_L_Dialog(self.dialog_manager,self.state,self.is_new_project)
            if self.state.data["Géométrie"].get("type_mur") in ["Mur en T  avec contrefort"] :
                dialog = FerraillageVoileMurT_ContrefortDialog(self.dialog_manager,self.state,self.is_new_project)
                
        elif name == "Semelle":
            if self.state.data["Géométrie"].get("type_mur") in ["Mur poids","Mur en T"] :
                dialog = FerraillageSemelleMur_T_P_Dialog(self.dialog_manager,self.state,self.is_new_project)
            if self.state.data["Géométrie"].get("type_mur") in ["Mur en L"] :
                dialog = FerraillageSemelleMur_L_Dialog(self.dialog_manager,self.state,self.is_new_project)
            if self.state.data["Géométrie"].get("type_mur") in ["Mur en T  avec contrefort"] :
                dialog = FerraillageSemelleMur_T_Contrefort_Dialog(self.dialog_manager,self.state,self.is_new_project)
        
        elif name == "Contrefort":
            dialog = FerraillageContrefortDialog(self.dialog_manager,self.state,self.is_new_project)
        dialog.exec()
        
    def show_bilans(self):
        dialog = None
        name = self.state.data["Géométrie"].get("type_mur") 
        if name == "Mur en T" :
            dialog = BilansMurTDialog(self.dialog_manager,self.state,self.is_new_project)
            
        elif name == "Mur en T  avec contrefort" :
            dialog = BilansMurTContrefortDialog(self.dialog_manager,self.state,self.is_new_project)
            
        elif name == "Mur en L":
            dialog = BilansMurLDialog(self.dialog_manager,self.state,self.is_new_project)
            
        elif name == "Mur poids":
            dialog = BilansMurPoidsDialog(self.dialog_manager,self.state,self.is_new_project)
            
        dialog.exec()
    
    def show_verifications(self):
        dialog = VerificationsDialog(state=self.state)
        dialog.exec()
      
    def reset_action_check(self,current):
        for name, action in self.rightActions.items():
            action.setChecked(name == current)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MurDeSoutenementProjectWindow()
    win.show()
    sys.exit(app.exec())               
