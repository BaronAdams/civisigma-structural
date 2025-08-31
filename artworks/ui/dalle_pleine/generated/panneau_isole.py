from PySide6.QtCore import (QRect)
from PySide6.QtGui import (QPixmap)
from PySide6.QtWidgets import (QCheckBox, QComboBox,
    QGroupBox, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QWidget)
from artworks.utils.resources_wrapper import PatchedQPixmap as QPixmap

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(334, 461)
        self.labelDessinPanneau = QLabel(Dialog)
        self.labelDessinPanneau.setObjectName(u"labelDessinPanneau")
        self.labelDessinPanneau.setGeometry(QRect(10, 60, 301, 161))
        self.labelDessinPanneau.setPixmap(QPixmap(u"../../../assets/svgs/geometrie-dalle.svg"))
        self.labelDessinPanneau.setScaledContents(True)
        self.groupBoxDimensionsPanneau = QGroupBox(Dialog)
        self.groupBoxDimensionsPanneau.setObjectName(u"groupBoxDimensionsPanneau")
        self.groupBoxDimensionsPanneau.setGeometry(QRect(30, 270, 281, 121))
        self.labelLx = QLabel(self.groupBoxDimensionsPanneau)
        self.labelLx.setObjectName(u"labelLx")
        self.labelLx.setGeometry(QRect(10, 30, 171, 21))
        self.labelLy = QLabel(self.groupBoxDimensionsPanneau)
        self.labelLy.setObjectName(u"labelLy")
        self.labelLy.setGeometry(QRect(10, 60, 171, 21))
        self.inputLx = QLineEdit(self.groupBoxDimensionsPanneau)
        self.inputLx.setObjectName(u"inputLx")
        self.inputLx.setGeometry(QRect(190, 30, 61, 22))
        self.inputLy = QLineEdit(self.groupBoxDimensionsPanneau)
        self.inputLy.setObjectName(u"inputLy")
        self.inputLy.setGeometry(QRect(190, 60, 61, 22))
        self.input_e = QLineEdit(self.groupBoxDimensionsPanneau)
        self.input_e.setObjectName(u"input_e")
        self.input_e.setGeometry(QRect(190, 90, 61, 22))
        self.label_e = QLabel(self.groupBoxDimensionsPanneau)
        self.label_e.setObjectName(u"label_e")
        self.label_e.setGeometry(QRect(10, 90, 151, 21))
        self.labelNaturePanneau = QLabel(Dialog)
        self.labelNaturePanneau.setObjectName(u"labelNaturePanneau")
        self.labelNaturePanneau.setGeometry(QRect(40, 20, 151, 21))
        self.comboBoxNaturePanneau = QComboBox(Dialog)
        self.comboBoxNaturePanneau.addItem("")
        self.comboBoxNaturePanneau.addItem("")
        self.comboBoxNaturePanneau.setObjectName(u"comboBoxNaturePanneau")
        self.comboBoxNaturePanneau.setGeometry(QRect(210, 20, 69, 22))
        self.horizontalLayoutWidget = QWidget(Dialog)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(30, 410, 281, 41))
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

        self.checkBoxPredimensionnement = QCheckBox(Dialog)
        self.checkBoxPredimensionnement.setObjectName(u"checkBoxPredimensionnement")
        self.checkBoxPredimensionnement.setGeometry(QRect(30, 234, 231, 20))

        self.retranslateUi(Dialog)


    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(u"Dialog")
        self.labelDessinPanneau.setText("")
        self.groupBoxDimensionsPanneau.setTitle(u"Dimensions de la dalle")
        self.labelLx.setText(u"Longueur petite port\u00e9e Lx (m)")
        self.labelLy.setText(u"Longueur grande port\u00e9e Ly (m)")
        self.label_e.setText(u"Epaisseur de la dalle e (m)")
        self.labelNaturePanneau.setText(u"Nature du panneau de dalle")
        self.comboBoxNaturePanneau.setItemText(0, u"Isol\u00e9")
        self.comboBoxNaturePanneau.setItemText(1, u"Continu")

        self.boutonPrecedent.setText(u"Pr\u00e9c\u00e9dent")
        self.boutonSuivant.setText(u"Suivant")
        self.boutonTerminer.setText(u"Terminer")
        self.checkBoxPredimensionnement.setText(u"Predimensionner l'\u00e9paisseur de la dalle")
    # retranslateUi

