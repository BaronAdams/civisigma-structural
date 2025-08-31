from PySide6.QtCore import QSize, QTimer
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication,  QDialog
from pathlib import Path
import sys
import math
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.generated.talus import Ui_Dialog
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import dalot_default_state

class TalusDialog(QDialog):
    def __init__(self, manager=None,state=dalot_default_state, is_new_project=True):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.boutonSuivant.setDefault(True)
        
        self.state = state
        self.manager = manager
        self.is_new_project = is_new_project
        
        self.set_dialog_title_and_icon()
        self.init_from_state()
        self.enable_disable_end_button()
        self.connect_slots()
    # setupUi
    
    def init_from_state(self):
        if self.state.data["Talus"].get("type_talus"):
            self.ui.comboBoxTypeTalus.setCurrentText(self.state.data["Talus"].get("type_talus"))
        
        if self.state.data["Talus"].get("angle_talus"):
            self.ui.inputAngleTalus.setText(str(self.state.data["Talus"].get("angle_talus")))
        self.ui.inputDistanceHorizontale.setText(str(round(self.state.data["Chaussée"].get("hauteur_remblai") / math.tan(math.radians(float(self.ui.inputAngleTalus.text()))),2)))
            
    def set_dialog_title_and_icon(self):
        self.setWindowTitle("Talus")
        dialog_icon = QIcon()
        dialog_icon.addFile("assets/pngs-icons/icon-talus.png", QSize(32,32), QIcon.Mode.Normal, QIcon.State.Off)
        self.setWindowIcon(dialog_icon)
        
    def connect_slots(self):
        self.ui.comboBoxTypeTalus.currentIndexChanged.connect(self.update_angle_talus)
        self.ui.boutonSuivant.clicked.connect(self.validate)
        self.ui.boutonPrecedent.clicked.connect(self.go_previous)
        self.ui.boutonTerminer.clicked.connect(self.end_validate)
    
    def results(self):
        return {
            "type_talus": self.ui.comboBoxTypeTalus.currentText(),
            "angle_talus": int(self.ui.inputAngleTalus.text()),
            "distance_horizontale": float(self.ui.inputDistanceHorizontale.text())  if self.ui.inputDistanceHorizontale.text() else None,
        }
    
    def validate(self):
        self.state.update("Talus",self.results())
        self.accept()
        self.manager.next()
    
    def go_previous(self):
        self.state.update("Talus",self.results())
        self.accept()
        self.manager.previous()
        
    def end_validate(self):
        self.state.update("Talus",self.results())
        self.accept()
        if self.state.data.get("WaitForRemakeCanvas"):        
            self.state.update("WaitForRemakeCanvas",False) 
            QTimer.singleShot(1000, self.manager.parent.update_canvas_)
    
    def closeEvent(self,event):
        if self.is_new_project:
            self.accept()
            self.manager.next()
        else:
            event.accept()
            if self.state.data.get("WaitForRemakeCanvas"):        
                self.state.update("WaitForRemakeCanvas",False) 
                QTimer.singleShot(1000, self.manager.parent.update_canvas_)
    
    def update_angle_talus(self,index):
        if index == 0:
            self.ui.inputAngleTalus.setText("63")
        elif index == 1:
            self.ui.inputAngleTalus.setText("45")
        elif index == 2:
            self.ui.inputAngleTalus.setText("33")
        elif index == 3:
            self.ui.inputAngleTalus.setText("27")
        elif index == 4:
            self.ui.inputAngleTalus.setText("18")
        elif index == 5:
            self.ui.inputAngleTalus.setText("14")
        d = self.state.data["Chaussée"].get("hauteur_remblai",0) / math.tan(math.radians(float(self.ui.inputAngleTalus.text())))
        self.ui.inputDistanceHorizontale.setText(str(round(d,2)))
            
    def enable_disable_end_button(self):
        if self.is_new_project:
            self.ui.boutonTerminer.setEnabled(False)
        else:
            self.ui.boutonTerminer.setEnabled(True)
            self.ui.boutonTerminer.setDefault(True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = TalusDialog()
    dialog.show()
    sys.exit(app.exec())

