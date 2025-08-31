from PySide6.QtCore import (QRect)
from PySide6.QtGui import (QPixmap)
from PySide6.QtWidgets import ( QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QWidget)
from artworks.utils.resources_wrapper import PatchedQPixmap as QPixmap

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.setEnabled(True)
        Dialog.resize(348, 484)
        self.labelDessinChaussee = QLabel(Dialog)
        self.labelDessinChaussee.setObjectName(u"labelDessinChaussee")
        self.labelDessinChaussee.setGeometry(QRect(20, 10, 311, 291))
        self.labelDessinChaussee.setPixmap(QPixmap(u"assets/svgs/voie_portee.svg"))
        self.labelDessinChaussee.setScaledContents(True)
        self.groupBoxParametresVoiePortee = QGroupBox(Dialog)
        self.groupBoxParametresVoiePortee.setObjectName(u"groupBoxParametresVoiePortee")
        self.groupBoxParametresVoiePortee.setGeometry(QRect(20, 310, 301, 101))
        self.labelUniteBiaisGeometrique = QLabel(self.groupBoxParametresVoiePortee)
        self.labelUniteBiaisGeometrique.setObjectName(u"labelUniteBiaisGeometrique")
        self.labelUniteBiaisGeometrique.setGeometry(QRect(260, 30, 31, 22))
        self.inputBiaisGeometrique = QLineEdit(self.groupBoxParametresVoiePortee)
        self.inputBiaisGeometrique.setObjectName(u"inputBiaisGeometrique")
        self.inputBiaisGeometrique.setGeometry(QRect(200, 30, 51, 22))
        self.labelBiaisGeometrique = QLabel(self.groupBoxParametresVoiePortee)
        self.labelBiaisGeometrique.setObjectName(u"labelBiaisGeometrique")
        self.labelBiaisGeometrique.setGeometry(QRect(10, 30, 141, 22))
        self.inputBiaisFranchissement = QLineEdit(self.groupBoxParametresVoiePortee)
        self.inputBiaisFranchissement.setObjectName(u"inputBiaisFranchissement")
        self.inputBiaisFranchissement.setGeometry(QRect(200, 60, 51, 22))
        self.labelBiaisFanchissement = QLabel(self.groupBoxParametresVoiePortee)
        self.labelBiaisFanchissement.setObjectName(u"labelBiaisFanchissement")
        self.labelBiaisFanchissement.setGeometry(QRect(10, 60, 181, 22))
        self.labelUniteBiaisFranchissement = QLabel(self.groupBoxParametresVoiePortee)
        self.labelUniteBiaisFranchissement.setObjectName(u"labelUniteBiaisFranchissement")
        self.labelUniteBiaisFranchissement.setGeometry(QRect(260, 60, 31, 22))
        self.horizontalLayoutWidget = QWidget(Dialog)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(80, 410, 239, 81))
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

        # QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(u"Dialog")
        self.labelDessinChaussee.setText("")
        self.groupBoxParametresVoiePortee.setTitle(u"Param\u00e8tres")
        self.labelUniteBiaisGeometrique.setText(u"grad")
        self.inputBiaisGeometrique.setText(u"100")
        self.labelBiaisGeometrique.setText(u"Biais g\u00e9om\u00e9trique (\ud835\udf11)   (*)")
        self.inputBiaisFranchissement.setText(u"100")
        self.labelBiaisFanchissement.setText(u"Biais de franchissement  (\ud835\udf11')   (*)")
        self.labelUniteBiaisFranchissement.setText(u"grad")
        self.boutonPrecedent.setText(u"Pr\u00e9cedent")
        self.boutonSuivant.setText(u"Suivant")
        self.boutonTerminer.setText(u"Terminer")
    # retranslateUi

