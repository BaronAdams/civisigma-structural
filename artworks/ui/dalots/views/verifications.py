from ..ui_files.verifications import *
from PySide6.QtWidgets import QDialog

class VerificationsDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Verifications()
        self.ui.setupUi(self)