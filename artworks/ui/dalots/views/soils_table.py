from PySide6.QtWidgets import QDialog, QApplication, QMessageBox
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.generated.soils_table import Ui_Dialog

class SoilsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent=None)
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.boutonSelectionner.setEnabled(False)
        self.ui.tableSols.resizeColumnsToContents()
        for col in range(self.ui.tableSols.columnCount()):
            current_width = self.ui.tableSols.columnWidth(col)
            if col == 3:
                self.ui.tableSols.setColumnWidth(3,current_width + 35)
            else:
                self.ui.tableSols.setColumnWidth(col,current_width + 10)
            
        self.selected_soil = None    
        self.connect_slots()

    def on_selected_soil(self):
        row = self.ui.tableSols.currentRow()
        if row >= 0:
            self.selected_soil = [self.ui.tableSols.item(row, col).text() for col in range(7)]
            self.accept()
            
    def get_selected_soil(self):
        return self.selected_soil

    def connect_slots(self):
        self.ui.tableSols.itemSelectionChanged.connect(self.toggle_select_button)
        self.ui.boutonSelectionner.clicked.connect(self.on_selected_soil)
        self.ui.boutonAnnuler.clicked.connect(self.reject)
        
    def toggle_select_button(self):
        self.ui.boutonSelectionner.setEnabled(bool(self.ui.tableSols.selectedItems()))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dialog = SoilsDialog()
    dialog.show()
    sys.exit(app.exec())