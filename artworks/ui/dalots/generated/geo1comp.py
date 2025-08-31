from PySide6.QtCore import QRect
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (QCheckBox, QComboBox,
    QGroupBox, QHBoxLayout, QLabel, QLineEdit,
    QPushButton,  QTextBrowser, QWidget)
from artworks.utils.resources_wrapper import PatchedQPixmap as QPixmap

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(582, 363)
        self.labelNombreOuvertures = QLabel(Dialog)
        self.labelNombreOuvertures.setObjectName(u"labelNombreOuvertures")
        self.labelNombreOuvertures.setGeometry(QRect(20, 12, 121, 16))
        self.checkBoxPredimensionnement = QCheckBox(Dialog)
        self.checkBoxPredimensionnement.setObjectName(u"checkBoxPredimensionnement")
        self.checkBoxPredimensionnement.setGeometry(QRect(310, 60, 271, 20))
        self.horizontalLayoutWidget = QWidget(Dialog)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(330, 310, 239, 51))
        self.layoutBoutonsEnvoi = QHBoxLayout(self.horizontalLayoutWidget)
        self.layoutBoutonsEnvoi.setObjectName(u"layoutBoutonsEnvoi")
        self.layoutBoutonsEnvoi.setContentsMargins(0, 0, 0, 0)
        self.pushButtonPrecedent = QPushButton(self.horizontalLayoutWidget)
        self.pushButtonPrecedent.setObjectName(u"pushButtonPrecedent")

        self.layoutBoutonsEnvoi.addWidget(self.pushButtonPrecedent)

        self.pushButtonSuivant = QPushButton(self.horizontalLayoutWidget)
        self.pushButtonSuivant.setObjectName(u"pushButtonSuivant")

        self.layoutBoutonsEnvoi.addWidget(self.pushButtonSuivant)

        self.pushButtonTerminer = QPushButton(self.horizontalLayoutWidget)
        self.pushButtonTerminer.setObjectName(u"pushButtonTerminer")
        self.pushButtonTerminer.setEnabled(False)

        self.layoutBoutonsEnvoi.addWidget(self.pushButtonTerminer)

        self.groupBoxDimensions = QGroupBox(Dialog)
        self.groupBoxDimensions.setObjectName(u"groupBoxDimensions")
        self.groupBoxDimensions.setGeometry(QRect(310, 100, 261, 181))
        self.labelH = QLabel(self.groupBoxDimensions)
        self.labelH.setObjectName(u"labelH")
        self.labelH.setGeometry(QRect(10, 20, 121, 22))
        self.labelH.setWordWrap(True)
        self.inputH = QLineEdit(self.groupBoxDimensions)
        self.inputH.setObjectName(u"inputH")
        self.inputH.setGeometry(QRect(140, 20, 51, 22))
        self.labelL = QLabel(self.groupBoxDimensions)
        self.labelL.setObjectName(u"labelL")
        self.labelL.setGeometry(QRect(10, 50, 121, 22))
        self.labelL.setWordWrap(True)
        self.inputL = QLineEdit(self.groupBoxDimensions)
        self.inputL.setObjectName(u"inputL")
        self.inputL.setGeometry(QRect(140, 50, 51, 22))
        self.input_er = QLineEdit(self.groupBoxDimensions)
        self.input_er.setObjectName(u"input_er")
        self.input_er.setGeometry(QRect(140, 110, 51, 22))
        self.input_ep = QLineEdit(self.groupBoxDimensions)
        self.input_ep.setObjectName(u"input_ep")
        self.input_ep.setGeometry(QRect(140, 140, 51, 22))
        self.input_et = QLineEdit(self.groupBoxDimensions)
        self.input_et.setObjectName(u"input_et")
        self.input_et.setGeometry(QRect(140, 80, 51, 22))
        self.label_unite_H = QLabel(self.groupBoxDimensions)
        self.label_unite_H.setObjectName(u"label_unite_H")
        self.label_unite_H.setGeometry(QRect(200, 20, 31, 22))
        self.label_unite_L = QLabel(self.groupBoxDimensions)
        self.label_unite_L.setObjectName(u"label_unite_L")
        self.label_unite_L.setGeometry(QRect(200, 50, 31, 22))
        self.label_unite_et = QLabel(self.groupBoxDimensions)
        self.label_unite_et.setObjectName(u"label_unite_et")
        self.label_unite_et.setGeometry(QRect(200, 80, 31, 22))
        self.label_unite_er = QLabel(self.groupBoxDimensions)
        self.label_unite_er.setObjectName(u"label_unite_er")
        self.label_unite_er.setGeometry(QRect(200, 110, 31, 22))
        self.label_unite_ep = QLabel(self.groupBoxDimensions)
        self.label_unite_ep.setObjectName(u"label_unite_ep")
        self.label_unite_ep.setGeometry(QRect(200, 140, 31, 22))
        self.label_et = QTextBrowser(self.groupBoxDimensions)
        self.label_et.setObjectName(u"label_et")
        self.label_et.setGeometry(QRect(10, 75, 121, 31))
        self.label_et.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);\n"
"border:none;")
        self.label_er = QTextBrowser(self.groupBoxDimensions)
        self.label_er.setObjectName(u"label_er")
        self.label_er.setGeometry(QRect(10, 105, 121, 31))
        self.label_er.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);\n"
"border:none;")
        self.label_ep = QTextBrowser(self.groupBoxDimensions)
        self.label_ep.setObjectName(u"label_ep")
        self.label_ep.setGeometry(QRect(10, 135, 131, 31))
        self.label_ep.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);\n"
"border:none;")
        self.comboBoxNombreOuvertures = QComboBox(Dialog)
        self.comboBoxNombreOuvertures.addItem("")
        self.comboBoxNombreOuvertures.addItem("")
        self.comboBoxNombreOuvertures.addItem("")
        self.comboBoxNombreOuvertures.setObjectName(u"comboBoxNombreOuvertures")
        self.comboBoxNombreOuvertures.setGeometry(QRect(140, 10, 69, 22))
        self.labelDessin = QLabel(Dialog)
        self.labelDessin.setObjectName(u"labelDessin")
        self.labelDessin.setGeometry(QRect(20, 60, 271, 211))
        self.labelDessin.setPixmap(QPixmap(u"assets/svgs/dalot1comp2D-final.png"))
        self.labelDessin.setScaledContents(True)

        self.retranslateUi(Dialog)

        # QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle("Dialog")
        self.labelNombreOuvertures.setText("Nombre d'ouvertures")
        self.checkBoxPredimensionnement.setText("Predimensionner les valeurs (donn\u00e9es en bleu)")
        self.pushButtonPrecedent.setText("Pr\u00e9cedent")
        self.pushButtonSuivant.setText("Suivant")
        self.pushButtonTerminer.setText("Terminer")
        self.groupBoxDimensions.setTitle("Dimensions")
        self.labelH.setText("Hauteur ouverture (H)")
        self.inputH.setText("")
        self.inputH.setPlaceholderText("0.00")
        self.labelL.setText("Largeur ouverture (L)")
        self.inputL.setPlaceholderText("0.00")
        self.input_er.setPlaceholderText("0.00")
        self.input_ep.setPlaceholderText("0.20")
        self.input_et.setPlaceholderText("0.00")
        self.label_unite_H.setText("m")
        self.label_unite_L.setText("m")
        self.label_unite_et.setText("m")
        self.label_unite_er.setText("m")
        self.label_unite_ep.setText("m")
        self.label_et.setHtml("<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Epaisseur tablier (<span style=\" font-size:12pt; font-weight:700; font-style:italic;\">e</span><span style=\" font-size:12pt; font-weight:700; font-style:italic; vertical-align:sub;\">t</span>)</p></body></html>")
        self.label_er.setHtml("<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Epaisseur radier (<span style=\" font-size:12pt; font-weight:700; font-style:italic;\">e</span><span style=\" font-size:12pt; font-weight:700; font-style:italic; vertical-align:sub;\">r</span>)</p></body></html>")
        self.label_ep.setHtml("<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Epaisseur pi\u00e9droit (<span style=\" font-size:12pt; font-weight:700; font-style:italic;\">e</span><span style=\" font-size:12pt; font-weight:700; font-style:italic; vertical-align:sub;\">p</span>)</p></body></html>")
        self.comboBoxNombreOuvertures.setItemText(0, "1")
        self.comboBoxNombreOuvertures.setItemText(1, "2")
        self.comboBoxNombreOuvertures.setItemText(2, "3")

        self.labelDessin.setText("")
    # retranslateUi