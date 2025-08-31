from PySide6.QtCore import (QRect,Qt)
from PySide6.QtGui import (QFont)
from PySide6.QtWidgets import (QCheckBox, QComboBox,
    QGroupBox, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTextBrowser, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(526, 344)
        self.groupBoxZoneImplantation = QGroupBox(Dialog)
        self.groupBoxZoneImplantation.setObjectName(u"groupBoxZoneImplantation")
        self.groupBoxZoneImplantation.setGeometry(QRect(10, 12, 501, 131))
        font = QFont()
        font.setPointSize(9)
        font.setBold(False)
        font.setItalic(False)
        self.groupBoxZoneImplantation.setFont(font)
        self.comboBoxAgressivite = QComboBox(self.groupBoxZoneImplantation)
        self.comboBoxAgressivite.addItem("")
        self.comboBoxAgressivite.addItem("")
        self.comboBoxAgressivite.addItem("")
        self.comboBoxAgressivite.addItem("")
        self.comboBoxAgressivite.setObjectName(u"comboBoxAgressivite")
        self.comboBoxAgressivite.setGeometry(QRect(100, 20, 81, 22))
        self.comboBoxAgressivite.setFont(font)
        self.labelAgressivite = QLabel(self.groupBoxZoneImplantation)
        self.labelAgressivite.setObjectName(u"labelAgressivite")
        self.labelAgressivite.setGeometry(QRect(10, 20, 91, 21))
        self.labelAgressivite.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.labelClasseDeSol = QLabel(self.groupBoxZoneImplantation)
        self.labelClasseDeSol.setObjectName(u"labelClasseDeSol")
        self.labelClasseDeSol.setGeometry(QRect(10, 50, 91, 20))
        self.comboBoxClasseDeSol = QComboBox(self.groupBoxZoneImplantation)
        self.comboBoxClasseDeSol.addItem("")
        self.comboBoxClasseDeSol.addItem("")
        self.comboBoxClasseDeSol.addItem("")
        self.comboBoxClasseDeSol.addItem("")
        self.comboBoxClasseDeSol.addItem("")
        self.comboBoxClasseDeSol.addItem("")
        self.comboBoxClasseDeSol.addItem("")
        self.comboBoxClasseDeSol.setObjectName(u"comboBoxClasseDeSol")
        self.comboBoxClasseDeSol.setGeometry(QRect(110, 50, 51, 22))
        self.comboBoxClasseDeSol.setFont(font)
        self.labelS = QLabel(self.groupBoxZoneImplantation)
        self.labelS.setObjectName(u"labelS")
        self.labelS.setGeometry(QRect(210, 50, 171, 20))
        self.inputS = QLineEdit(self.groupBoxZoneImplantation)
        self.inputS.setObjectName(u"inputS")
        self.inputS.setGeometry(QRect(420, 50, 41, 22))
        self.inputS.setStyleSheet(u"background-color: rgb(208, 208, 208);\n"
"")
        self.inputS.setReadOnly(True)
        self.labelCoefficientPartielDeModele = QLabel(self.groupBoxZoneImplantation)
        self.labelCoefficientPartielDeModele.setObjectName(u"labelCoefficientPartielDeModele")
        self.labelCoefficientPartielDeModele.setGeometry(QRect(10, 85, 161, 31))
        self.label_agr = QLabel(self.groupBoxZoneImplantation)
        self.label_agr.setObjectName(u"label_agr")
        self.label_agr.setGeometry(QRect(210, 20, 171, 20))
        self.input_agr = QLineEdit(self.groupBoxZoneImplantation)
        self.input_agr.setObjectName(u"input_agr")
        self.input_agr.setGeometry(QRect(420, 20, 41, 22))
        self.input_agr.setStyleSheet(u"background-color: rgb(208, 208, 208);\n"
"")
        self.input_agr.setReadOnly(True)
        self.textBrowser_agr = QTextBrowser(self.groupBoxZoneImplantation)
        self.textBrowser_agr.setObjectName(u"textBrowser_agr")
        self.textBrowser_agr.setGeometry(QRect(350, 14, 41, 31))
        self.textBrowser_agr.setStyleSheet(u"background-color: rgba(255, 255, 255, 0);\n"
"border:none;")
        self.textBrowser_S = QTextBrowser(self.groupBoxZoneImplantation)
        self.textBrowser_S.setObjectName(u"textBrowser_S")
        self.textBrowser_S.setGeometry(QRect(387, 46, 31, 31))
        self.textBrowser_S.setStyleSheet(u"background-color: rgba(255, 255, 255, 0);\n"
"border:none;")
        self.labelUnite_agr = QLabel(self.groupBoxZoneImplantation)
        self.labelUnite_agr.setObjectName(u"labelUnite_agr")
        self.labelUnite_agr.setGeometry(QRect(468, 20, 41, 21))
        self.textBrowserCoefficientPartielDeModele = QTextBrowser(self.groupBoxZoneImplantation)
        self.textBrowserCoefficientPartielDeModele.setObjectName(u"textBrowserCoefficientPartielDeModele")
        self.textBrowserCoefficientPartielDeModele.setGeometry(QRect(166, 85, 71, 51))
        self.textBrowserCoefficientPartielDeModele.setStyleSheet(u"background-color: rgba(255, 255, 255, 0);\n"
"border:none;")
        self.inputCoefficientPartielDeModele = QLineEdit(self.groupBoxZoneImplantation)
        self.inputCoefficientPartielDeModele.setObjectName(u"inputCoefficientPartielDeModele")
        self.inputCoefficientPartielDeModele.setGeometry(QRect(210, 90, 41, 22))
        self.inputCoefficientPartielDeModele.setStyleSheet(u"background-color: rgb(208, 208, 208);\n"
"")
        self.inputCoefficientPartielDeModele.setReadOnly(True)
        self.groupBoxClassificationOuvrage = QGroupBox(Dialog)
        self.groupBoxClassificationOuvrage.setObjectName(u"groupBoxClassificationOuvrage")
        self.groupBoxClassificationOuvrage.setGeometry(QRect(10, 155, 501, 101))
        font1 = QFont()
        font1.setPointSize(9)
        font1.setBold(False)
        self.groupBoxClassificationOuvrage.setFont(font1)
        self.comboBoxCategorieImportance = QComboBox(self.groupBoxClassificationOuvrage)
        self.comboBoxCategorieImportance.addItem("")
        self.comboBoxCategorieImportance.addItem("")
        self.comboBoxCategorieImportance.addItem("")
        self.comboBoxCategorieImportance.addItem("")
        self.comboBoxCategorieImportance.setObjectName(u"comboBoxCategorieImportance")
        self.comboBoxCategorieImportance.setGeometry(QRect(150, 20, 41, 22))
        font2 = QFont()
        font2.setPointSize(10)
        font2.setBold(False)
        self.comboBoxCategorieImportance.setFont(font2)
        self.labelMobilite = QLabel(self.groupBoxClassificationOuvrage)
        self.labelMobilite.setObjectName(u"labelMobilite")
        self.labelMobilite.setGeometry(QRect(10, 60, 61, 21))
        self.comboBoxMobilite = QComboBox(self.groupBoxClassificationOuvrage)
        self.comboBoxMobilite.addItem("")
        self.comboBoxMobilite.addItem("")
        self.comboBoxMobilite.addItem("")
        self.comboBoxMobilite.setObjectName(u"comboBoxMobilite")
        self.comboBoxMobilite.setGeometry(QRect(70, 60, 231, 22))
        self.comboBoxMobilite.setFont(font1)
        self.labelCategorieImportance = QLabel(self.groupBoxClassificationOuvrage)
        self.labelCategorieImportance.setObjectName(u"labelCategorieImportance")
        self.labelCategorieImportance.setGeometry(QRect(10, 20, 131, 21))
        self.labelCoefficientImportance = QLabel(self.groupBoxClassificationOuvrage)
        self.labelCoefficientImportance.setObjectName(u"labelCoefficientImportance")
        self.labelCoefficientImportance.setGeometry(QRect(230, 20, 141, 21))
        self.inputCoefficientImportance = QLineEdit(self.groupBoxClassificationOuvrage)
        self.inputCoefficientImportance.setObjectName(u"inputCoefficientImportance")
        self.inputCoefficientImportance.setGeometry(QRect(397, 20, 41, 22))
        self.inputCoefficientImportance.setStyleSheet(u"background-color: rgb(208, 208, 208);\n"
"")
        self.inputCoefficientImportance.setReadOnly(True)
        self.labelFacteurR = QLabel(self.groupBoxClassificationOuvrage)
        self.labelFacteurR.setObjectName(u"labelFacteurR")
        self.labelFacteurR.setGeometry(QRect(320, 60, 51, 21))
        self.textBrowserFacteurR = QTextBrowser(self.groupBoxClassificationOuvrage)
        self.textBrowserFacteurR.setObjectName(u"textBrowserFacteurR")
        self.textBrowserFacteurR.setGeometry(QRect(364, 57, 31, 31))
        self.textBrowserFacteurR.setStyleSheet(u"background-color: rgba(255, 255, 255, 0);\n"
"border:none;")
        self.inputFacteurR = QLineEdit(self.groupBoxClassificationOuvrage)
        self.inputFacteurR.setObjectName(u"inputFacteurR")
        self.inputFacteurR.setGeometry(QRect(397, 60, 41, 22))
        self.inputFacteurR.setStyleSheet(u"background-color: rgb(208, 208, 208);\n"
"")
        self.inputFacteurR.setReadOnly(True)
        self.textBrowserCoefficientImportance = QTextBrowser(self.groupBoxClassificationOuvrage)
        self.textBrowserCoefficientImportance.setObjectName(u"textBrowserCoefficientImportance")
        self.textBrowserCoefficientImportance.setGeometry(QRect(369, 16, 21, 31))
        self.textBrowserCoefficientImportance.setStyleSheet(u"background-color: rgba(255, 255, 255, 0);\n"
"border:none;")
        self.checkBoxSkipDimensionnementSismique = QCheckBox(Dialog)
        self.checkBoxSkipDimensionnementSismique.setObjectName(u"checkBoxSkipDimensionnementSismique")
        self.checkBoxSkipDimensionnementSismique.setGeometry(QRect(20, 260, 421, 31))
        self.checkBoxSkipDimensionnementSismique.setFont(font1)
        self.horizontalLayoutWidget = QWidget(Dialog)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(210, 300, 301, 41))
        self.layoutBoutonsEnvoi = QHBoxLayout(self.horizontalLayoutWidget)
        self.layoutBoutonsEnvoi.setObjectName(u"layoutBoutonsEnvoi")
        self.layoutBoutonsEnvoi.setContentsMargins(0, 0, 0, 0)
        self.boutonPrecedent = QPushButton(self.horizontalLayoutWidget)
        self.boutonPrecedent.setObjectName(u"boutonPrecedent")

        self.layoutBoutonsEnvoi.addWidget(self.boutonPrecedent)

        self.boutonSuivant = QPushButton(self.horizontalLayoutWidget)
        self.boutonSuivant.setObjectName(u"boutonSuivant")

        self.layoutBoutonsEnvoi.addWidget(self.boutonSuivant)

        self.boutonTerminer = QPushButton(self.horizontalLayoutWidget)
        self.boutonTerminer.setObjectName(u"boutonTerminer")
        self.boutonTerminer.setEnabled(False)

        self.layoutBoutonsEnvoi.addWidget(self.boutonTerminer)


        self.retranslateUi(Dialog)


    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(u"Dialog")
        self.groupBoxZoneImplantation.setTitle(u"Zone d'implantation")
        self.comboBoxAgressivite.setItemText(0, u"Faible")
        self.comboBoxAgressivite.setItemText(1, u"Mod\u00e9r\u00e9e")
        self.comboBoxAgressivite.setItemText(2, u"Moyenne")
        self.comboBoxAgressivite.setItemText(3, u"Forte")

        self.labelAgressivite.setText(u"Agressivit\u00e9")
        self.labelClasseDeSol.setText(u"Classe de sol")
        self.comboBoxClasseDeSol.setItemText(0, u"A")
        self.comboBoxClasseDeSol.setItemText(1, u"B")
        self.comboBoxClasseDeSol.setItemText(2, u"C")
        self.comboBoxClasseDeSol.setItemText(3, u"D")
        self.comboBoxClasseDeSol.setItemText(4, u"E")
        self.comboBoxClasseDeSol.setItemText(5, u"S1")
        self.comboBoxClasseDeSol.setItemText(6, u"S2")

        self.labelS.setText(u"Param\u00e8tre caract\u00e9ristique du sol ")
        self.inputS.setText(u"1")
        self.labelCoefficientPartielDeModele.setText(u"Co\u00e9fficient partiel de modele")
        self.label_agr.setText(u"Acc\u00e9l\u00e9ration de r\u00e9f\u00e9rence")
        self.input_agr.setText(u"0.7")
        self.textBrowser_agr.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:11pt; font-style:italic;\">a</span><span style=\" font-size:11pt; font-style:italic; vertical-align:sub;\">gr</span></p></body></html>")
        self.textBrowser_S.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:11pt; font-style:italic;\">S</span></p></body></html>")
        self.labelUnite_agr.setText(u"m\u00b2/s")
        self.textBrowserCoefficientPartielDeModele.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:11pt; font-style:italic;\">\u03b3</span><span style=\" font-size:11pt; font-style:italic; vertical-align:sub;\">R;d;v</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:11pt; font-style:italic; vertical-align:sub;\"><br /></p></body></html>")
        self.inputCoefficientPartielDeModele.setText(u"1")
        self.groupBoxClassificationOuvrage.setTitle(u"Classification structurelle de l'ouvrage")
        self.comboBoxCategorieImportance.setItemText(0, u"I")
        self.comboBoxCategorieImportance.setItemText(1, u"II")
        self.comboBoxCategorieImportance.setItemText(2, u"III")
        self.comboBoxCategorieImportance.setItemText(3, u"IV")

        self.labelMobilite.setText(u"Mobilit\u00e9")
        self.comboBoxMobilite.setItemText(0, u"Libre d\u00e9pla\u00e7able jusqu'\u00e0 300.\u03b1.St.S")
        self.comboBoxMobilite.setItemText(1, u"Libre d\u00e9pla\u00e7able jusqu'\u00e0 200.\u03b1.St.S")
        self.comboBoxMobilite.setItemText(2, u"Autre (mur ancr\u00e9, encastr\u00e9, non d\u00e9pl\u00e7cable)")

        self.labelCategorieImportance.setText(u"Cat\u00e9gorie d'importance")
        self.labelCoefficientImportance.setText(u"Co\u00e9fficient d'importance")
        self.inputCoefficientImportance.setText(u"0.8")
        self.labelFacteurR.setText(u"Facteur")
        self.textBrowserFacteurR.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:11pt; font-style:italic;\">r</span></p></body></html>")
        self.inputFacteurR.setText(u"2")
        self.textBrowserCoefficientImportance.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:11pt; font-style:italic;\">\u03b3</span><span style=\" font-size:11pt; font-style:italic; vertical-align:sub;\">I</span></p></body></html>")
        self.checkBoxSkipDimensionnementSismique.setText(u"Ignorer le dimensionnement sismique")
        self.boutonPrecedent.setText(u"Pr\u00e9c\u00e9dent")
        self.boutonSuivant.setText(u"Suivant")
        self.boutonTerminer.setText(u"Terminer")
    # retranslateUi


