from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QGroupBox, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QWidget)
from artworks.utils.resources_wrapper import PatchedQPixmap as QPixmap

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(443, 231)
        self.groupBoxInformationsOuvrage = QGroupBox(Dialog)
        self.groupBoxInformationsOuvrage.setObjectName(u"groupBoxInformationsOuvrage")
        self.groupBoxInformationsOuvrage.setGeometry(QRect(10, 10, 421, 181))
        self.labelNomOuvrage = QLabel(self.groupBoxInformationsOuvrage)
        self.labelNomOuvrage.setObjectName(u"labelNomOuvrage")
        self.labelNomOuvrage.setGeometry(QRect(10, 30, 101, 21))
        self.inputTypeOuvrage = QLineEdit(self.groupBoxInformationsOuvrage)
        self.inputTypeOuvrage.setObjectName(u"inputTypeOuvrage")
        self.inputTypeOuvrage.setGeometry(QRect(160, 30, 241, 22))
        self.labelDescriptionOuvrage = QLabel(self.groupBoxInformationsOuvrage)
        self.labelDescriptionOuvrage.setObjectName(u"labelDescriptionOuvrage")
        self.labelDescriptionOuvrage.setGeometry(QRect(10, 60, 131, 21))
        self.inputEmplacementFichier = QLineEdit(self.groupBoxInformationsOuvrage)
        self.inputEmplacementFichier.setObjectName(u"inputEmplacementFichier")
        self.inputEmplacementFichier.setGeometry(QRect(160, 140, 211, 22))
        self.labelEmplacementFichier = QLabel(self.groupBoxInformationsOuvrage)
        self.labelEmplacementFichier.setObjectName(u"labelEmplacementFichier")
        self.labelEmplacementFichier.setGeometry(QRect(10, 140, 131, 21))
        self.boutonEmplacementFichier = QPushButton(self.groupBoxInformationsOuvrage)
        self.boutonEmplacementFichier.setObjectName(u"boutonEmplacementFichier")
        self.boutonEmplacementFichier.setGeometry(QRect(370, 139, 31, 24))
        icon = QIcon()
        icon.addFile(u"assets/icons-2x/folder-horizontal-open.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.boutonEmplacementFichier.setIcon(icon)
        self.inputDescriptionOuvrage = QLineEdit(self.groupBoxInformationsOuvrage)
        self.inputDescriptionOuvrage.setObjectName(u"inputDescriptionOuvrage")
        self.inputDescriptionOuvrage.setGeometry(QRect(160, 60, 241, 71))
        self.inputDescriptionOuvrage.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.boutonAccepter = QPushButton(Dialog)
        self.boutonAccepter.setObjectName(u"boutonAccepter")
        self.boutonAccepter.setGeometry(QRect(270, 200, 75, 24))
        self.boutonAnnuler = QPushButton(Dialog)
        self.boutonAnnuler.setObjectName(u"boutonAnnuler")
        self.boutonAnnuler.setGeometry(QRect(360, 200, 75, 24))

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.groupBoxInformationsOuvrage.setTitle(QCoreApplication.translate("Dialog", u"Informations de l'ouvrage", None))
        self.labelNomOuvrage.setText(QCoreApplication.translate("Dialog", u"Nom de l'ouvrage", None))
        self.inputTypeOuvrage.setText(QCoreApplication.translate("Dialog", u"POTEAU", None))
        self.labelDescriptionOuvrage.setText(QCoreApplication.translate("Dialog", u"Description de l'ouvrage", None))
        self.inputEmplacementFichier.setText(QCoreApplication.translate("Dialog", u"C:\\Users\\USER\\Documents", None))
        self.labelEmplacementFichier.setText(QCoreApplication.translate("Dialog", u"Emplacement du fichier", None))
        self.boutonEmplacementFichier.setText("")
        self.inputDescriptionOuvrage.setText(QCoreApplication.translate("Dialog", u"Description POTEAU", None))
        self.boutonAccepter.setText(QCoreApplication.translate("Dialog", u"Accepter", None))
        self.boutonAnnuler.setText(QCoreApplication.translate("Dialog", u"Annuler", None))
    # retranslateUi

