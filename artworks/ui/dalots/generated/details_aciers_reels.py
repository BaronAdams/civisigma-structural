from PySide6.QtCore import (QRect)
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QComboBox, QGroupBox,
    QLabel, QLineEdit, QPushButton,
    QTextBrowser)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(281, 205)
        self.groupBox = QGroupBox(Dialog)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(10, 10, 261, 151))
        self.label_7 = QLabel(self.groupBox)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(210, 90, 31, 16))
        self.inputEspacement = QLineEdit(self.groupBox)
        self.inputEspacement.setObjectName(u"inputEspacement")
        self.inputEspacement.setGeometry(QRect(140, 90, 61, 21))
        font = QFont()
        font.setPointSize(9)
        font.setBold(False)
        self.inputEspacement.setFont(font)
        self.inputEspacement.setStyleSheet(u"background-color: rgb(208, 208, 208);")
        self.inputEspacement.setReadOnly(True)
        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(10, 30, 101, 16))
        self.label_6 = QLabel(self.groupBox)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(10, 90, 71, 16))
        self.textBrowser = QTextBrowser(self.groupBox)
        self.textBrowser.setObjectName(u"textBrowser")
        self.textBrowser.setGeometry(QRect(80, 85, 71, 31))
        self.textBrowser.setStyleSheet(u"background-color: rgba(0, 0, 0,0);\n"
"border: none;")
        self.label_8 = QLabel(self.groupBox)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(210, 30, 31, 16))
        self.textBrowser_2 = QTextBrowser(self.groupBox)
        self.textBrowser_2.setObjectName(u"textBrowser_2")
        self.textBrowser_2.setGeometry(QRect(110, 25, 21, 31))
        self.textBrowser_2.setStyleSheet(u"background-color: rgba(0, 0, 0,0);\n"
"border: none;")
        self.textBrowser_3 = QTextBrowser(self.groupBox)
        self.textBrowser_3.setObjectName(u"textBrowser_3")
        self.textBrowser_3.setGeometry(QRect(110, 55, 21, 31))
        self.textBrowser_3.setStyleSheet(u"background-color: rgba(0, 0, 0,0);\n"
"border: none;")
        self.label_10 = QLabel(self.groupBox)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(10, 60, 101, 16))
        self.inputNbBarres = QLineEdit(self.groupBox)
        self.inputNbBarres.setObjectName(u"inputNbBarres")
        self.inputNbBarres.setGeometry(QRect(140, 60, 61, 21))
        self.inputNbBarres.setFont(font)
        self.inputNbBarres.setStyleSheet(u"background-color: rgb(208, 208, 208);")
        self.inputNbBarres.setReadOnly(True)
        self.textBrowser_4 = QTextBrowser(self.groupBox)
        self.textBrowser_4.setObjectName(u"textBrowser_4")
        self.textBrowser_4.setGeometry(QRect(80, 115, 71, 31))
        self.textBrowser_4.setStyleSheet(u"background-color: rgba(0, 0, 0,0);\n"
"border: none;")
        self.inputSectionReelle = QLineEdit(self.groupBox)
        self.inputSectionReelle.setObjectName(u"inputSectionReelle")
        self.inputSectionReelle.setGeometry(QRect(140, 120, 61, 21))
        self.inputSectionReelle.setFont(font)
        self.inputSectionReelle.setStyleSheet(u"background-color: rgb(208, 208, 208);")
        self.inputSectionReelle.setReadOnly(True)
        self.label_9 = QLabel(self.groupBox)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(210, 120, 31, 16))
        self.label_11 = QLabel(self.groupBox)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(10, 120, 71, 16))
        self.comboBox = QComboBox(self.groupBox)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(140, 30, 61, 22))
        self.boutonAppliquer = QPushButton(Dialog)
        self.boutonAppliquer.setObjectName(u"boutonAppliquer")
        self.boutonAppliquer.setGeometry(QRect(200, 169, 71, 24))

        self.retranslateUi(Dialog)

        # QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(u"Dialog")
        self.groupBox.setTitle(u"A1")
        self.label_7.setText(u"cm")
        self.inputEspacement.setText("")
        self.label_5.setText(u"Diam\u00e8tre \u00e0 utiliser")
        self.label_6.setText(u"Espacement")
        self.textBrowser.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt; font-weight:700; font-style:italic;\">S</span><span style=\" font-size:10pt; font-weight:700; font-style:italic; vertical-align:sub;\">max,slabs</span></p></body></html>")
        self.label_8.setText(u"mm")
        self.textBrowser_2.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt; font-weight:700; font-style:italic;\">d</span></p></body></html>")
        self.textBrowser_3.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt; font-weight:700; font-style:italic;\">n</span></p></body></html>")
        self.label_10.setText(u"Nombre de barres")
        self.inputNbBarres.setText("")
        self.textBrowser_4.setHtml(u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt; font-weight:700; font-style:italic;\">A</span><span style=\" font-size:10pt; font-weight:700; font-style:italic; vertical-align:sub;\">s,reel</span></p></body></html>")
        self.inputSectionReelle.setText("")
        self.label_9.setText(u"cm\u00b2")
        self.label_11.setText(u"Section r\u00e9elle")
        self.comboBox.setItemText(0, "")
        self.comboBox.setItemText(1, u"8")
        self.comboBox.setItemText(2, u"10")
        self.comboBox.setItemText(3, u"12")
        self.comboBox.setItemText(4, u"14")
        self.comboBox.setItemText(5, u"16")
        self.comboBox.setItemText(6, u"20")
        self.comboBox.setItemText(7, u"25")
        self.comboBox.setItemText(8, u"32")
        self.comboBox.setItemText(9, u"40")

        self.comboBox.setCurrentText("")
        self.boutonAppliquer.setText(u"Appliquer")
    # retranslateUi

