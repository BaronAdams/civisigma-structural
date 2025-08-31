from PySide6.QtCore import (QRect,QSize)
from PySide6.QtGui import (QIcon)
from PySide6.QtWidgets import ( QComboBox, QHBoxLayout, QLabel, QPushButton, QWidget)
from artworks.utils.resources_wrapper import PatchedQPixmap as QPixmap

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(343, 215)
        icon = QIcon()
        icon.addFile(u"assets/icons-2x/document-text.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        Dialog.setWindowIcon(icon)
        self.horizontalLayoutWidget = QWidget(Dialog)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(30, 20, 281, 31))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.labelGeotechnique = QLabel(self.horizontalLayoutWidget)
        self.labelGeotechnique.setObjectName(u"labelGeotechnique")
        self.labelGeotechnique.setStyleSheet(u"background-color: rgb(255, 170, 127);")

        self.horizontalLayout.addWidget(self.labelGeotechnique)

        self.comboBoxNormeGeotechnique = QComboBox(self.horizontalLayoutWidget)
        self.comboBoxNormeGeotechnique.addItem("")
        self.comboBoxNormeGeotechnique.setObjectName(u"comboBoxNormeGeotechnique")

        self.horizontalLayout.addWidget(self.comboBoxNormeGeotechnique)

        self.horizontalLayoutWidget_2 = QWidget(Dialog)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(30, 120, 281, 31))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.labelBetonArme = QLabel(self.horizontalLayoutWidget_2)
        self.labelBetonArme.setObjectName(u"labelBetonArme")
        self.labelBetonArme.setStyleSheet(u"background-color: rgb(255, 170, 127);")

        self.horizontalLayout_2.addWidget(self.labelBetonArme)

        self.comboBoxNormeBetonArme = QComboBox(self.horizontalLayoutWidget_2)
        self.comboBoxNormeBetonArme.addItem("")
        self.comboBoxNormeBetonArme.setObjectName(u"comboBoxNormeBetonArme")

        self.horizontalLayout_2.addWidget(self.comboBoxNormeBetonArme)

        self.horizontalLayoutWidget_3 = QWidget(Dialog)
        self.horizontalLayoutWidget_3.setObjectName(u"horizontalLayoutWidget_3")
        self.horizontalLayoutWidget_3.setGeometry(QRect(30, 70, 281, 31))
        self.horizontalLayout_3 = QHBoxLayout(self.horizontalLayoutWidget_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.labelSismique = QLabel(self.horizontalLayoutWidget_3)
        self.labelSismique.setObjectName(u"labelSismique")
        self.labelSismique.setStyleSheet(u"background-color: rgb(255, 170, 127);")

        self.horizontalLayout_3.addWidget(self.labelSismique)

        self.comboBoxNormeSismique = QComboBox(self.horizontalLayoutWidget_3)
        self.comboBoxNormeSismique.addItem("")
        self.comboBoxNormeSismique.setObjectName(u"comboBoxNormeSismique")

        self.horizontalLayout_3.addWidget(self.comboBoxNormeSismique)

        self.horizontalLayoutWidget_4 = QWidget(Dialog)
        self.horizontalLayoutWidget_4.setObjectName(u"horizontalLayoutWidget_4")
        self.horizontalLayoutWidget_4.setGeometry(QRect(70, 170, 241, 31))
        self.layoutBoutonsEnvoi = QHBoxLayout(self.horizontalLayoutWidget_4)
        self.layoutBoutonsEnvoi.setObjectName(u"layoutBoutonsEnvoi")
        self.layoutBoutonsEnvoi.setContentsMargins(0, 0, 0, 0)
        self.boutonSuivant = QPushButton(self.horizontalLayoutWidget_4)
        self.boutonSuivant.setObjectName(u"boutonSuivant")

        self.layoutBoutonsEnvoi.addWidget(self.boutonSuivant)

        self.boutonTerminer = QPushButton(self.horizontalLayoutWidget_4)
        self.boutonTerminer.setObjectName(u"boutonTerminer")
        self.boutonTerminer.setEnabled(False)

        self.layoutBoutonsEnvoi.addWidget(self.boutonTerminer)


        self.retranslateUi(Dialog)

        # QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(u"Normes")
        self.labelGeotechnique.setText(u"G\u00e9otechnique")
        self.comboBoxNormeGeotechnique.setItemText(0, u"Eurocode 7")

        self.labelBetonArme.setText(u"B\u00e9ton arm\u00e9")
        self.comboBoxNormeBetonArme.setItemText(0, u"Eurocode 2")

        self.labelSismique.setText(u"Sismique")
        self.comboBoxNormeSismique.setItemText(0, u"Eurocode 8")

        self.boutonSuivant.setText(u"Suivant")
        self.boutonTerminer.setText(u"Terminer")
    # retranslateUi

