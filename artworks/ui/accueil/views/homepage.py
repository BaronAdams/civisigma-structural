from PySide6.QtCore import QStandardPaths
from PySide6.QtWidgets import QMainWindow, QDialog, QFileDialog, QMessageBox
import os

# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.accueil.generated.homepage import *
from artworks.ui.accueil.generated.new_project_dialog import Ui_Dialog as Ui_New_Project_Dialog
# sys.path.append(str(current_dir.parent.parent))
from artworks.ui.dalots.views.project_window import DalotProjectWindow
from artworks.ui.murs_de_soutenement.views.project_window import MurDeSoutenementProjectWindow
from artworks.ui.dalle_pleine.views.project_window import DallePleineProjectWindow
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import ProjetState

class ProjectDialog(QDialog):
    def __init__(self, project_state:ProjetState,icon_path, parent=None):
        super().__init__(parent)
        self.project_state = project_state
        self.overwrite_confirmed = False
        
        self.ui = Ui_New_Project_Dialog()
        self.ui.setupUi(self)
        self.setWindowTitle(f"Nouveau projet - {self.project_state.type_ouvrage}")
        dialog_icon = QIcon()
        dialog_icon.addFile(icon_path, QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        self.ui.inputEmplacementFichier.setText(self.project_state.chemin)
        self.ui.inputEmplacementFichier.setReadOnly(True)
        self.ui.boutonEmplacementFichier.clicked.connect(self.browse_path)
        self.ui.inputTypeOuvrage.setText(self.project_state.type_ouvrage)
        self.ui.inputDescriptionOuvrage.setText(f"{self.project_state.description}")

        self.ui.boutonAccepter.clicked.connect(self.validate)
        self.ui.boutonAnnuler.clicked.connect(self.close)


    def browse_path(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Choisir l'emplacement", self.ui.inputEmplacementFichier.text(), "CVSTR files (*.cvstr)")
        if file_path:
            self.ui.inputEmplacementFichier.setText(file_path)
            if os.path.exists(file_path):
                self.overwrite_confirmed = True
            else:
                self.overwrite_confirmed = False

    def validate(self):
        if not self.ui.inputTypeOuvrage.text().strip():
            QMessageBox.warning(self, "Informations manquantes", "Veuillez entrer un nom pour l'ouvrage associé au projet")
            return
         # 1. Créer le state
        self.project_state.nom = self.ui.inputTypeOuvrage.text()
        self.project_state.description = self.ui.inputDescriptionOuvrage.text()
        self.project_state.chemin = self.ui.inputEmplacementFichier.text()
        
        if os.path.exists(self.ui.inputEmplacementFichier.text()) and not self.overwrite_confirmed:
            msg_box = QMessageBox(self)
            msg_box.setIcon(QMessageBox.Icon.Warning)
            msg_box.setWindowTitle("Fichier existant")
            msg_box.setText(f"Un fichier nommé '{os.path.basename(self.ui.inputEmplacementFichier.text())}' existe déjà.\nVoulez-vous l’écraser ?")

            btn_oui = msg_box.addButton("Oui", QMessageBox.ButtonRole.YesRole)
            btn_non = msg_box.addButton("Non", QMessageBox.ButtonRole.NoRole)
            msg_box.setDefaultButton(btn_non)

            msg_box.exec()
            if msg_box.clickedButton() != btn_oui:
                return
            else :
                success = self.project_state.save(parent_widget=self)
                if success:
                    self.accept()
            self.overwrite_confirmed = False
        else:
            success = self.project_state.save(parent_widget=self)
            if success:
                self.accept()

class HomePageWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setFixedSize(858, 694)
        self.setWindowTitle(u"CiviSigma Structural Software v1.0.2(Page d'accueil)")
        window_icon = QIcon()
        window_icon.addFile(u"assets/pngs-icons/logo-partial.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.data_projects_windows = {
            "Dalot":{
                "type_ouvrage":"Dalot",
                "description": "<ul><li><b>Dimensionnement d'un dalot en béton armé sous ouvrage droit ou biais</b></li><li><b>Vérification à l'ELS (limite contrainte acier, limite contrainte béton, maitrise de fissuration, flèche) </b> </li><li><b>Dimensionnement des murs en aile du dalot (si présence)</b></li><li><b>Vérification à la stablité externe (si présence des murs en aile) (glissement, excentrement, capacité portante, tassement, verifications sismiques) </b> </li><li><b>Vérification à la stabilité interne des murs en aile (si présence) </b> </li></ul>",
                "img_path":"assets/téléchargement (3).jpeg",
                "icon_path":"assets/pngs-icons/homeicon-dalot.png",
                "window_class": DalotProjectWindow
            },
            "Mur de soutenement":{
                "type_ouvrage":"Mur de soutenement",
                "description": "<ul><li><b>Dimensionnement d'un mur de soutènement en béton armé</b></li><li><b>Vérification à la stablité externe (glissement, excentrement, capacité portante, tassement, verifications sismiques) </b> </li><li><b>Vérification à la stablité interne (limite contrainte acier, limite contrainte béton, maitrise de fissuration, flèche)</b></li></ul>",
                "img_path":"assets/téléchargement (5).jpeg",
                "icon_path":"assets/pngs-icons/homeicon-mur-soutènement.png",
                "window_class": MurDeSoutenementProjectWindow
            },
            "Dalle pleine":{
                "type_ouvrage":"Dalle pleine",
                "description": "<ul><li><b>Dimensionnement d'un panneau de dalle en béton armé d'un bâtiment sous charge continu </b> </li><li> <b>Vérification à l'ELS (limite contrainte acier, limite contrainte béton, maitrise de fissuration, flèche)</b></li><ul>",
                "img_path":"assets/téléchargement (5).jpeg",
                "icon_path":"assets/pngs-icons/homeicon-slab.png",
                "window_class": DallePleineProjectWindow
            },
        }
        # self.boutonReservoirs.setIconSize(QSize(41, 41))
        self.setWindowIcon(window_icon)
        self.ui.boutonDalots.clicked.connect(lambda checked, d=self.data_projects_windows["Dalot"]: self.open_new_project_dialog(d))
        self.ui.boutonDallePleine.clicked.connect(lambda checked, d=self.data_projects_windows["Dalle pleine"]: self.open_new_project_dialog(d))
        self.ui.boutonMursDeSoutenement.mousePressEvent = lambda event : self.open_new_project_dialog(self.data_projects_windows["Mur de soutenement"])
        
    def open_new_project_dialog(self, data_project_window):
        self.ui.bottomDescription.setText(data_project_window["description"])
        self.ui.bottomImage.setPixmap(QPixmap(data_project_window["img_path"]))
        project_state = ProjetState(
            nom= data_project_window["type_ouvrage"].upper(),
            description= "Description " + data_project_window["type_ouvrage"].upper(),
            chemin = os.path.join(QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DocumentsLocation), f'{data_project_window["type_ouvrage"].lower()}.cvstr'),
            type_ouvrage= data_project_window["type_ouvrage"]
        )
        
        dialog = ProjectDialog(project_state, data_project_window["icon_path"], self)
        if dialog.exec():
            self.hide()
            self.launch_window_project(data_project_window["window_class"](dialog.project_state, is_new_project = True))

    def launch_window_project(self, window):
        window.show()
