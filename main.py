from PySide6.QtGui import QFont, QFontDatabase
from PySide6.QtWidgets import QApplication
import sys
from artworks.ui.accueil.views.homepage import HomePageWindow

def launch_app():
    if __name__ == "__main__":
        app = QApplication(sys.argv)
        romanica_font_id = QFontDatabase.addApplicationFont("assets/fonts/Raleway-VariableFont_wght.ttf")
        if romanica_font_id != -1:
            romanica_font_families = QFontDatabase.applicationFontFamilies(romanica_font_id)
            romanica_font = romanica_font_families[0]
        window = HomePageWindow()
        window.ui.pushButton.setFont(QFont(romanica_font,11))
        window.ui.pushButton_2.setFont(QFont(romanica_font,11))
        window.ui.pushButton_3.setFont(QFont(romanica_font,11))
        window.show()
        sys.exit(app.exec())
        
launch_app()