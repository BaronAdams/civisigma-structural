from PySide6.QtCore import (QRect,Qt)
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (QAbstractScrollArea, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QRadioButton, QScrollArea, QVBoxLayout,
    QWidget)
from artworks.utils.resources_wrapper import PatchedQPixmap as QPixmap

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(757, 690)
        self.labelB = QLabel(Dialog)
        self.labelB.setObjectName(u"labelB")
        self.labelB.setGeometry(QRect(20, 10, 81, 21))
        self.labelD = QLabel(Dialog)
        self.labelD.setObjectName(u"labelD")
        self.labelD.setGeometry(QRect(20, 40, 91, 21))
        self.inputB = QLineEdit(Dialog)
        self.inputB.setObjectName(u"inputB")
        self.inputB.setGeometry(QRect(120, 10, 61, 22))
        self.inputB.setStyleSheet(u"background-color: rgb(208, 208, 208);")
        self.inputB.setReadOnly(True)
        self.inputD = QLineEdit(Dialog)
        self.inputD.setObjectName(u"inputD")
        self.inputD.setGeometry(QRect(120, 40, 61, 22))
        self.inputD.setStyleSheet(u"background-color: rgb(208, 208, 208);")
        self.inputD.setReadOnly(True)
        self.labelTypeSol = QLabel(Dialog)
        self.labelTypeSol.setObjectName(u"labelTypeSol")
        self.labelTypeSol.setGeometry(QRect(20, 150, 71, 21))
        self.radioButtonSolHomogene = QRadioButton(Dialog)
        self.radioButtonSolHomogene.setObjectName(u"radioButtonSolHomogene")
        self.radioButtonSolHomogene.setGeometry(QRect(20, 180, 101, 20))
        self.radioButtonSolHomogene.setChecked(True)
        self.radioButtonSolHeterogene = QRadioButton(Dialog)
        self.radioButtonSolHeterogene.setObjectName(u"radioButtonSolHeterogene")
        self.radioButtonSolHeterogene.setGeometry(QRect(150, 180, 101, 20))
        self.scrollAreaSolHomogene = QScrollArea(Dialog)
        self.scrollAreaSolHomogene.setObjectName(u"scrollAreaSolHomogene")
        self.scrollAreaSolHomogene.setGeometry(QRect(20, 210, 291, 221))
        self.scrollAreaSolHomogene.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 289, 219))
        self.verticalLayout_3 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.labelEm = QLabel(self.scrollAreaWidgetContents)
        self.labelEm.setObjectName(u"labelEm")

        self.verticalLayout_3.addWidget(self.labelEm)

        self.inputEm = QLineEdit(self.scrollAreaWidgetContents)
        self.inputEm.setObjectName(u"inputEm")

        self.verticalLayout_3.addWidget(self.inputEm)

        self.labelPLim_eq = QLabel(self.scrollAreaWidgetContents)
        self.labelPLim_eq.setObjectName(u"labelPLim_eq")

        self.verticalLayout_3.addWidget(self.labelPLim_eq)

        self.inputPLim_eq = QLineEdit(self.scrollAreaWidgetContents)
        self.inputPLim_eq.setObjectName(u"inputPLim_eq")

        self.verticalLayout_3.addWidget(self.inputPLim_eq)

        self.boutonMiseAJourSchema1 = QPushButton(self.scrollAreaWidgetContents)
        self.boutonMiseAJourSchema1.setObjectName(u"boutonMiseAJourSchema1")

        self.verticalLayout_3.addWidget(self.boutonMiseAJourSchema1)

        self.scrollAreaSolHomogene.setWidget(self.scrollAreaWidgetContents)
        self.scrollAreaSolHeterogene = QScrollArea(Dialog)
        self.scrollAreaSolHeterogene.setObjectName(u"scrollAreaSolHeterogene")
        self.scrollAreaSolHeterogene.setGeometry(QRect(20, 470, 295, 341))
        self.scrollAreaSolHeterogene.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.scrollAreaSolHeterogene.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustIgnored)
        self.scrollAreaSolHeterogene.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 276, 522))
        self.verticalLayout = QVBoxLayout(self.scrollAreaWidgetContents_2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_6 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout.addWidget(self.label_6)

        self.inputE1 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE1.setObjectName(u"inputE1")

        self.horizontalLayout.addWidget(self.inputE1)

        self.label_8 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout.addWidget(self.label_8)

        self.inputPLim1 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim1.setObjectName(u"inputPLim1")

        self.horizontalLayout.addWidget(self.inputPLim1)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.labelE2 = QLabel(self.scrollAreaWidgetContents_2)
        self.labelE2.setObjectName(u"labelE2")

        self.horizontalLayout_2.addWidget(self.labelE2)

        self.inputE2 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE2.setObjectName(u"inputE2")

        self.horizontalLayout_2.addWidget(self.inputE2)

        self.label_9 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_2.addWidget(self.label_9)

        self.inputPLim2 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim2.setObjectName(u"inputPLim2")

        self.horizontalLayout_2.addWidget(self.inputPLim2)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_11 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_3.addWidget(self.label_11)

        self.inputE3 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE3.setObjectName(u"inputE3")

        self.horizontalLayout_3.addWidget(self.inputE3)

        self.label_10 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_3.addWidget(self.label_10)

        self.inputPLim3 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim3.setObjectName(u"inputPLim3")

        self.horizontalLayout_3.addWidget(self.inputPLim3)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_13 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_4.addWidget(self.label_13)

        self.inputE4 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE4.setObjectName(u"inputE4")

        self.horizontalLayout_4.addWidget(self.inputE4)

        self.label_12 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_4.addWidget(self.label_12)

        self.inputPLim4 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim4.setObjectName(u"inputPLim4")

        self.horizontalLayout_4.addWidget(self.inputPLim4)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_17 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_5.addWidget(self.label_17)

        self.inputE5 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE5.setObjectName(u"inputE5")

        self.horizontalLayout_5.addWidget(self.inputE5)

        self.label_16 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_16.setObjectName(u"label_16")

        self.horizontalLayout_5.addWidget(self.label_16)

        self.inputPLim5 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim5.setObjectName(u"inputPLim5")

        self.horizontalLayout_5.addWidget(self.inputPLim5)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_15 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_15.setObjectName(u"label_15")

        self.horizontalLayout_6.addWidget(self.label_15)

        self.inputE6 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE6.setObjectName(u"inputE6")

        self.horizontalLayout_6.addWidget(self.inputE6)

        self.label_14 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_14.setObjectName(u"label_14")

        self.horizontalLayout_6.addWidget(self.label_14)

        self.inputPLim6 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim6.setObjectName(u"inputPLim6")

        self.horizontalLayout_6.addWidget(self.inputPLim6)


        self.verticalLayout.addLayout(self.horizontalLayout_6)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_19 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_19.setObjectName(u"label_19")

        self.horizontalLayout_7.addWidget(self.label_19)

        self.inputE7 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE7.setObjectName(u"inputE7")

        self.horizontalLayout_7.addWidget(self.inputE7)

        self.label_18 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_18.setObjectName(u"label_18")

        self.horizontalLayout_7.addWidget(self.label_18)

        self.inputPLim7 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim7.setObjectName(u"inputPLim7")

        self.horizontalLayout_7.addWidget(self.inputPLim7)


        self.verticalLayout.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_23 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_23.setObjectName(u"label_23")

        self.horizontalLayout_8.addWidget(self.label_23)

        self.inputE8 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE8.setObjectName(u"inputE8")

        self.horizontalLayout_8.addWidget(self.inputE8)

        self.label_22 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_22.setObjectName(u"label_22")

        self.horizontalLayout_8.addWidget(self.label_22)

        self.inputPLim8 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim8.setObjectName(u"inputPLim8")

        self.horizontalLayout_8.addWidget(self.inputPLim8)


        self.verticalLayout.addLayout(self.horizontalLayout_8)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_21 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_21.setObjectName(u"label_21")

        self.horizontalLayout_9.addWidget(self.label_21)

        self.inputE9 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE9.setObjectName(u"inputE9")

        self.horizontalLayout_9.addWidget(self.inputE9)

        self.label_20 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_20.setObjectName(u"label_20")

        self.horizontalLayout_9.addWidget(self.label_20)

        self.inputPLim9 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim9.setObjectName(u"inputPLim9")

        self.horizontalLayout_9.addWidget(self.inputPLim9)


        self.verticalLayout.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_29 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_29.setObjectName(u"label_29")

        self.horizontalLayout_10.addWidget(self.label_29)

        self.inputE10 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE10.setObjectName(u"inputE10")

        self.horizontalLayout_10.addWidget(self.inputE10)

        self.label_24 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_24.setObjectName(u"label_24")

        self.horizontalLayout_10.addWidget(self.label_24)

        self.inputPLim10 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim10.setObjectName(u"inputPLim10")

        self.horizontalLayout_10.addWidget(self.inputPLim10)


        self.verticalLayout.addLayout(self.horizontalLayout_10)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_39 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_39.setObjectName(u"label_39")

        self.horizontalLayout_11.addWidget(self.label_39)

        self.inputE11 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE11.setObjectName(u"inputE11")

        self.horizontalLayout_11.addWidget(self.inputE11)

        self.label_38 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_38.setObjectName(u"label_38")

        self.horizontalLayout_11.addWidget(self.label_38)

        self.inputPLim11 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim11.setObjectName(u"inputPLim11")

        self.horizontalLayout_11.addWidget(self.inputPLim11)


        self.verticalLayout.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_34 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_34.setObjectName(u"label_34")

        self.horizontalLayout_12.addWidget(self.label_34)

        self.inputE12 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE12.setObjectName(u"inputE12")

        self.horizontalLayout_12.addWidget(self.inputE12)

        self.label_30 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_30.setObjectName(u"label_30")

        self.horizontalLayout_12.addWidget(self.label_30)

        self.inputPLim12 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim12.setObjectName(u"inputPLim12")

        self.horizontalLayout_12.addWidget(self.inputPLim12)


        self.verticalLayout.addLayout(self.horizontalLayout_12)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_40 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_40.setObjectName(u"label_40")

        self.horizontalLayout_13.addWidget(self.label_40)

        self.inputE13 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE13.setObjectName(u"inputE13")

        self.horizontalLayout_13.addWidget(self.inputE13)

        self.label_33 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_33.setObjectName(u"label_33")

        self.horizontalLayout_13.addWidget(self.label_33)

        self.inputPLim13 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim13.setObjectName(u"inputPLim13")

        self.horizontalLayout_13.addWidget(self.inputPLim13)


        self.verticalLayout.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.label_37 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_37.setObjectName(u"label_37")

        self.horizontalLayout_14.addWidget(self.label_37)

        self.inputE14 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE14.setObjectName(u"inputE14")

        self.horizontalLayout_14.addWidget(self.inputE14)

        self.label_32 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_32.setObjectName(u"label_32")

        self.horizontalLayout_14.addWidget(self.label_32)

        self.inputPLim14 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim14.setObjectName(u"inputPLim14")

        self.horizontalLayout_14.addWidget(self.inputPLim14)


        self.verticalLayout.addLayout(self.horizontalLayout_14)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.label_25 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_25.setObjectName(u"label_25")

        self.horizontalLayout_15.addWidget(self.label_25)

        self.inputE15 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE15.setObjectName(u"inputE15")

        self.horizontalLayout_15.addWidget(self.inputE15)

        self.label_35 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_35.setObjectName(u"label_35")

        self.horizontalLayout_15.addWidget(self.label_35)

        self.inputPLim15 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim15.setObjectName(u"inputPLim15")

        self.horizontalLayout_15.addWidget(self.inputPLim15)


        self.verticalLayout.addLayout(self.horizontalLayout_15)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_28 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_28.setObjectName(u"label_28")

        self.horizontalLayout_16.addWidget(self.label_28)

        self.inputE16 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputE16.setObjectName(u"inputE16")

        self.horizontalLayout_16.addWidget(self.inputE16)

        self.label_36 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_36.setObjectName(u"label_36")

        self.horizontalLayout_16.addWidget(self.label_36)

        self.inputPLim16 = QLineEdit(self.scrollAreaWidgetContents_2)
        self.inputPLim16.setObjectName(u"inputPLim16")

        self.horizontalLayout_16.addWidget(self.inputPLim16)


        self.verticalLayout.addLayout(self.horizontalLayout_16)

        self.boutonMiseAJourSchema2 = QPushButton(self.scrollAreaWidgetContents_2)
        self.boutonMiseAJourSchema2.setObjectName(u"boutonMiseAJourSchema2")

        self.verticalLayout.addWidget(self.boutonMiseAJourSchema2)

        self.scrollAreaSolHeterogene.setWidget(self.scrollAreaWidgetContents_2)
        self.labelDessin = QLabel(Dialog)
        self.labelDessin.setObjectName(u"labelDessin")
        self.labelDessin.setGeometry(QRect(270, 20, 471, 131))
        self.labelDessin.setPixmap(QPixmap(u"assets/images/semelle-tassement.svg"))
        self.labelDessin.setScaledContents(True)
        self.horizontalLayoutWidget = QWidget(Dialog)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(420, 650, 311, 41))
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

        self.horizontalLayoutWidget_2 = QWidget(Dialog)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(330, 190, 401, 451))
        self.layoutDessin = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.layoutDessin.setObjectName(u"layoutDessin")
        self.layoutDessin.setContentsMargins(0, 0, 0, 0)
        self.groupBox = QGroupBox(Dialog)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(10, 70, 231, 80))
        self.inputDistanced = QLineEdit(self.groupBox)
        self.inputDistanced.setObjectName(u"inputDistanced")
        self.inputDistanced.setGeometry(QRect(110, 50, 61, 22))
        self.inputDistanced.setStyleSheet(u"")
        self.inputDistanced.setReadOnly(True)
        self.inputBetai = QLineEdit(self.groupBox)
        self.inputBetai.setObjectName(u"inputBetai")
        self.inputBetai.setGeometry(QRect(110, 20, 61, 22))
        self.inputBetai.setStyleSheet(u"")
        self.inputBetai.setReadOnly(True)
        self.labelBetai = QLabel(self.groupBox)
        self.labelBetai.setObjectName(u"labelBetai")
        self.labelBetai.setGeometry(QRect(10, 20, 81, 21))
        self.labelDistanced = QLabel(self.groupBox)
        self.labelDistanced.setObjectName(u"labelDistanced")
        self.labelDistanced.setGeometry(QRect(10, 50, 101, 21))

        self.retranslateUi(Dialog)

    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(u"Dialog")
        self.labelB.setText(u"Largeur B (m)")
        self.labelD.setText(u"Profondeur D(m)")
        self.inputD.setText("")
        self.labelTypeSol.setText(u"Type de sol")
        self.radioButtonSolHomogene.setText(u"Sol homog\u00e8ne")
        self.radioButtonSolHeterogene.setText(u"Sol h\u00e9t\u00e9rog\u00e8ne")
        self.labelEm.setText(u"Module pressiom\u00e9trique Em (MPa)")
        self.inputEm.setText(u"0.0")
        self.labelPLim_eq.setText(u"Pression limite \u00e9quivalente  pLim_eq (MPa)")
        self.inputPLim_eq.setText(u"0.0")
        self.boutonMiseAJourSchema1.setText(u"Mettre \u00e0 jour le sch\u00e9ma")
        self.label_6.setText(u"E1 (MPa)")
        self.inputE1.setText(u"0.0")
        self.label_8.setText(u"pLim1 (MPa)")
        self.inputPLim1.setText(u"0.0 ")
        self.labelE2.setText(u"E2 (MPa)")
        self.inputE2.setText(u"0.0")
        self.label_9.setText(u"pLim2 (MPa)")
        self.inputPLim2.setText(u"0.0 ")
        self.label_11.setText(u"E3 (MPa)")
        self.inputE3.setText(u"0.0 ")
        self.label_10.setText(u"pLim3 (MPa)")
        self.inputPLim3.setText(u"0.0 ")
        self.label_13.setText(u"E4 (MPa)")
        self.inputE4.setText(u"0.0 ")
        self.label_12.setText(u"pLim4 (MPa)")
        self.inputPLim4.setText(u"0.0 ")
        self.label_17.setText(u"E5 (MPa)")
        self.inputE5.setText(u"0.0 ")
        self.label_16.setText(u"pLim5 (MPa)")
        self.inputPLim5.setText(u"0.0 ")
        self.label_15.setText(u"E6 (MPa)")
        self.inputE6.setText(u"0.0 ")
        self.label_14.setText(u"pLim6 (MPa)")
        self.inputPLim6.setText(u"0.0 ")
        self.label_19.setText(u"E7 (MPa)")
        self.inputE7.setText(u"0.0 ")
        self.label_18.setText(u"pLim7 (MPa)")
        self.inputPLim7.setText(u"0.0 ")
        self.label_23.setText(u"E8 (MPa)")
        self.inputE8.setText(u"0.0 ")
        self.label_22.setText(u"pLim8 (MPa)")
        self.inputPLim8.setText(u"0.0 ")
        self.label_21.setText(u"E9 (MPa)")
        self.inputE9.setText(u"0.0 ")
        self.label_20.setText(u"pLim9 (MPa)")
        self.inputPLim9.setText(u"0.0 ")
        self.label_29.setText(u"E10 (MPa)")
        self.inputE10.setText(u"0.0")
        self.label_24.setText(u"pLim10 (MPa)")
        self.inputPLim10.setText(u"0.0 ")
        self.label_39.setText(u"E11 (MPa)")
        self.inputE11.setText(u"0.0")
        self.label_38.setText(u"pLim11 (MPa)")
        self.inputPLim11.setText(u"0.0 ")
        self.label_34.setText(u"E12 (MPa)")
        self.inputE12.setText(u"0.0 ")
        self.label_30.setText(u"pLim12 (MPa)")
        self.inputPLim12.setText(u"0.0 ")
        self.label_40.setText(u"E13 (MPa)")
        self.inputE13.setText(u"0.0 ")
        self.label_33.setText(u"pLim13 (MPa)")
        self.inputPLim13.setText(u"0.0 ")
        self.label_37.setText(u"E14 (MPa)")
        self.inputE14.setText(u"0.0 ")
        self.label_32.setText(u"pLim14 (MPa)")
        self.inputPLim14.setText(u"0.0 ")
        self.label_25.setText(u"E15 (MPa)")
        self.inputE15.setText(u"0.0 ")
        self.label_35.setText(u"pLim15 (MPa)")
        self.inputPLim15.setText(u"0.0 ")
        self.label_28.setText(u"E16 (MPa)")
        self.inputE16.setText(u"0.0 ")
        self.label_36.setText(u"pLim16 (MPa)")
        self.inputPLim16.setText(u"0.0 ")
        self.boutonMiseAJourSchema2.setText(u"Mettre \u00e0 jour le sch\u00e9ma")
        self.labelDessin.setText("")
        self.boutonPrecedent.setText(u"Pr\u00e9c\u00e9dent")
        self.boutonSuivant.setText(u"Suivant")
        self.boutonTerminer.setText(u"Terminer")
        self.groupBox.setTitle(u"Proximit\u00e9 d'un talus pr\u00e8s de la semelle")
        self.inputDistanced.setText(u"0.0")
        self.inputBetai.setText(u"0.0")
        self.labelBetai.setText(u"Angle \u03b2i  (\u00b0)")
        self.labelDistanced.setText(u"Distance d (en m)")
    # retranslateUi

