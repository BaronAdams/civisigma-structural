from PySide6.QtCore import (QRect, Qt)
from PySide6.QtGui import (QFont)
from PySide6.QtWidgets import (QAbstractItemView,
    QLabel, QPushButton, QTableWidget,
    QTableWidgetItem)
from artworks.utils.resources_wrapper import PatchedQPixmap as QPixmap

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(744, 419)
        self.tableSols = QTableWidget(Dialog)
        if (self.tableSols.columnCount() < 7):
            self.tableSols.setColumnCount(7)
        font = QFont()
        font.setBold(True)
        font.setItalic(False)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setFont(font);
        self.tableSols.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setFont(font);
        self.tableSols.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setFont(font);
        self.tableSols.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        __qtablewidgetitem3.setFont(font);
        self.tableSols.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        __qtablewidgetitem4.setFont(font);
        self.tableSols.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        font1 = QFont()
        font1.setBold(True)
        __qtablewidgetitem5 = QTableWidgetItem()
        __qtablewidgetitem5.setFont(font1);
        self.tableSols.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        __qtablewidgetitem6.setFont(font1);
        self.tableSols.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        if (self.tableSols.rowCount() < 22):
            self.tableSols.setRowCount(22)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tableSols.setItem(0, 0, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tableSols.setItem(0, 1, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tableSols.setItem(0, 2, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tableSols.setItem(0, 3, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.tableSols.setItem(0, 4, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.tableSols.setItem(0, 5, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.tableSols.setItem(0, 6, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.tableSols.setItem(1, 0, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.tableSols.setItem(1, 1, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.tableSols.setItem(1, 2, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.tableSols.setItem(1, 3, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.tableSols.setItem(1, 4, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.tableSols.setItem(1, 5, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.tableSols.setItem(1, 6, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.tableSols.setItem(2, 0, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.tableSols.setItem(2, 1, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.tableSols.setItem(2, 2, __qtablewidgetitem23)
        __qtablewidgetitem24 = QTableWidgetItem()
        self.tableSols.setItem(2, 3, __qtablewidgetitem24)
        __qtablewidgetitem25 = QTableWidgetItem()
        self.tableSols.setItem(2, 4, __qtablewidgetitem25)
        __qtablewidgetitem26 = QTableWidgetItem()
        self.tableSols.setItem(2, 5, __qtablewidgetitem26)
        __qtablewidgetitem27 = QTableWidgetItem()
        self.tableSols.setItem(2, 6, __qtablewidgetitem27)
        __qtablewidgetitem28 = QTableWidgetItem()
        self.tableSols.setItem(3, 0, __qtablewidgetitem28)
        __qtablewidgetitem29 = QTableWidgetItem()
        self.tableSols.setItem(3, 1, __qtablewidgetitem29)
        __qtablewidgetitem30 = QTableWidgetItem()
        self.tableSols.setItem(3, 2, __qtablewidgetitem30)
        __qtablewidgetitem31 = QTableWidgetItem()
        self.tableSols.setItem(3, 3, __qtablewidgetitem31)
        __qtablewidgetitem32 = QTableWidgetItem()
        self.tableSols.setItem(3, 4, __qtablewidgetitem32)
        __qtablewidgetitem33 = QTableWidgetItem()
        self.tableSols.setItem(3, 5, __qtablewidgetitem33)
        __qtablewidgetitem34 = QTableWidgetItem()
        self.tableSols.setItem(3, 6, __qtablewidgetitem34)
        __qtablewidgetitem35 = QTableWidgetItem()
        self.tableSols.setItem(4, 0, __qtablewidgetitem35)
        __qtablewidgetitem36 = QTableWidgetItem()
        self.tableSols.setItem(4, 1, __qtablewidgetitem36)
        __qtablewidgetitem37 = QTableWidgetItem()
        self.tableSols.setItem(4, 2, __qtablewidgetitem37)
        __qtablewidgetitem38 = QTableWidgetItem()
        self.tableSols.setItem(4, 3, __qtablewidgetitem38)
        __qtablewidgetitem39 = QTableWidgetItem()
        self.tableSols.setItem(4, 4, __qtablewidgetitem39)
        __qtablewidgetitem40 = QTableWidgetItem()
        self.tableSols.setItem(4, 5, __qtablewidgetitem40)
        __qtablewidgetitem41 = QTableWidgetItem()
        self.tableSols.setItem(4, 6, __qtablewidgetitem41)
        __qtablewidgetitem42 = QTableWidgetItem()
        self.tableSols.setItem(5, 0, __qtablewidgetitem42)
        __qtablewidgetitem43 = QTableWidgetItem()
        self.tableSols.setItem(5, 1, __qtablewidgetitem43)
        __qtablewidgetitem44 = QTableWidgetItem()
        self.tableSols.setItem(5, 2, __qtablewidgetitem44)
        __qtablewidgetitem45 = QTableWidgetItem()
        self.tableSols.setItem(5, 3, __qtablewidgetitem45)
        __qtablewidgetitem46 = QTableWidgetItem()
        self.tableSols.setItem(5, 4, __qtablewidgetitem46)
        __qtablewidgetitem47 = QTableWidgetItem()
        self.tableSols.setItem(5, 5, __qtablewidgetitem47)
        __qtablewidgetitem48 = QTableWidgetItem()
        self.tableSols.setItem(5, 6, __qtablewidgetitem48)
        __qtablewidgetitem49 = QTableWidgetItem()
        self.tableSols.setItem(6, 0, __qtablewidgetitem49)
        __qtablewidgetitem50 = QTableWidgetItem()
        self.tableSols.setItem(6, 1, __qtablewidgetitem50)
        __qtablewidgetitem51 = QTableWidgetItem()
        self.tableSols.setItem(6, 2, __qtablewidgetitem51)
        __qtablewidgetitem52 = QTableWidgetItem()
        self.tableSols.setItem(6, 3, __qtablewidgetitem52)
        __qtablewidgetitem53 = QTableWidgetItem()
        self.tableSols.setItem(6, 4, __qtablewidgetitem53)
        __qtablewidgetitem54 = QTableWidgetItem()
        self.tableSols.setItem(6, 5, __qtablewidgetitem54)
        __qtablewidgetitem55 = QTableWidgetItem()
        self.tableSols.setItem(6, 6, __qtablewidgetitem55)
        __qtablewidgetitem56 = QTableWidgetItem()
        self.tableSols.setItem(7, 0, __qtablewidgetitem56)
        __qtablewidgetitem57 = QTableWidgetItem()
        self.tableSols.setItem(7, 1, __qtablewidgetitem57)
        __qtablewidgetitem58 = QTableWidgetItem()
        self.tableSols.setItem(7, 2, __qtablewidgetitem58)
        __qtablewidgetitem59 = QTableWidgetItem()
        self.tableSols.setItem(7, 3, __qtablewidgetitem59)
        __qtablewidgetitem60 = QTableWidgetItem()
        self.tableSols.setItem(7, 4, __qtablewidgetitem60)
        __qtablewidgetitem61 = QTableWidgetItem()
        self.tableSols.setItem(7, 5, __qtablewidgetitem61)
        __qtablewidgetitem62 = QTableWidgetItem()
        self.tableSols.setItem(7, 6, __qtablewidgetitem62)
        __qtablewidgetitem63 = QTableWidgetItem()
        self.tableSols.setItem(8, 0, __qtablewidgetitem63)
        __qtablewidgetitem64 = QTableWidgetItem()
        self.tableSols.setItem(8, 1, __qtablewidgetitem64)
        __qtablewidgetitem65 = QTableWidgetItem()
        self.tableSols.setItem(8, 2, __qtablewidgetitem65)
        __qtablewidgetitem66 = QTableWidgetItem()
        self.tableSols.setItem(8, 3, __qtablewidgetitem66)
        __qtablewidgetitem67 = QTableWidgetItem()
        self.tableSols.setItem(8, 4, __qtablewidgetitem67)
        __qtablewidgetitem68 = QTableWidgetItem()
        self.tableSols.setItem(8, 5, __qtablewidgetitem68)
        __qtablewidgetitem69 = QTableWidgetItem()
        self.tableSols.setItem(8, 6, __qtablewidgetitem69)
        __qtablewidgetitem70 = QTableWidgetItem()
        self.tableSols.setItem(9, 0, __qtablewidgetitem70)
        __qtablewidgetitem71 = QTableWidgetItem()
        self.tableSols.setItem(9, 1, __qtablewidgetitem71)
        __qtablewidgetitem72 = QTableWidgetItem()
        self.tableSols.setItem(9, 2, __qtablewidgetitem72)
        __qtablewidgetitem73 = QTableWidgetItem()
        self.tableSols.setItem(9, 3, __qtablewidgetitem73)
        __qtablewidgetitem74 = QTableWidgetItem()
        self.tableSols.setItem(9, 4, __qtablewidgetitem74)
        __qtablewidgetitem75 = QTableWidgetItem()
        self.tableSols.setItem(9, 5, __qtablewidgetitem75)
        __qtablewidgetitem76 = QTableWidgetItem()
        self.tableSols.setItem(9, 6, __qtablewidgetitem76)
        __qtablewidgetitem77 = QTableWidgetItem()
        self.tableSols.setItem(10, 0, __qtablewidgetitem77)
        __qtablewidgetitem78 = QTableWidgetItem()
        self.tableSols.setItem(10, 1, __qtablewidgetitem78)
        __qtablewidgetitem79 = QTableWidgetItem()
        self.tableSols.setItem(10, 2, __qtablewidgetitem79)
        __qtablewidgetitem80 = QTableWidgetItem()
        self.tableSols.setItem(10, 3, __qtablewidgetitem80)
        __qtablewidgetitem81 = QTableWidgetItem()
        self.tableSols.setItem(10, 4, __qtablewidgetitem81)
        __qtablewidgetitem82 = QTableWidgetItem()
        self.tableSols.setItem(10, 5, __qtablewidgetitem82)
        __qtablewidgetitem83 = QTableWidgetItem()
        self.tableSols.setItem(10, 6, __qtablewidgetitem83)
        __qtablewidgetitem84 = QTableWidgetItem()
        self.tableSols.setItem(11, 0, __qtablewidgetitem84)
        __qtablewidgetitem85 = QTableWidgetItem()
        self.tableSols.setItem(11, 1, __qtablewidgetitem85)
        __qtablewidgetitem86 = QTableWidgetItem()
        self.tableSols.setItem(11, 2, __qtablewidgetitem86)
        __qtablewidgetitem87 = QTableWidgetItem()
        self.tableSols.setItem(11, 3, __qtablewidgetitem87)
        __qtablewidgetitem88 = QTableWidgetItem()
        self.tableSols.setItem(11, 4, __qtablewidgetitem88)
        __qtablewidgetitem89 = QTableWidgetItem()
        self.tableSols.setItem(11, 5, __qtablewidgetitem89)
        __qtablewidgetitem90 = QTableWidgetItem()
        self.tableSols.setItem(11, 6, __qtablewidgetitem90)
        __qtablewidgetitem91 = QTableWidgetItem()
        self.tableSols.setItem(12, 0, __qtablewidgetitem91)
        __qtablewidgetitem92 = QTableWidgetItem()
        self.tableSols.setItem(12, 1, __qtablewidgetitem92)
        __qtablewidgetitem93 = QTableWidgetItem()
        self.tableSols.setItem(12, 2, __qtablewidgetitem93)
        __qtablewidgetitem94 = QTableWidgetItem()
        self.tableSols.setItem(12, 3, __qtablewidgetitem94)
        __qtablewidgetitem95 = QTableWidgetItem()
        self.tableSols.setItem(12, 4, __qtablewidgetitem95)
        __qtablewidgetitem96 = QTableWidgetItem()
        self.tableSols.setItem(12, 5, __qtablewidgetitem96)
        __qtablewidgetitem97 = QTableWidgetItem()
        self.tableSols.setItem(12, 6, __qtablewidgetitem97)
        __qtablewidgetitem98 = QTableWidgetItem()
        self.tableSols.setItem(13, 0, __qtablewidgetitem98)
        __qtablewidgetitem99 = QTableWidgetItem()
        self.tableSols.setItem(13, 1, __qtablewidgetitem99)
        __qtablewidgetitem100 = QTableWidgetItem()
        self.tableSols.setItem(13, 2, __qtablewidgetitem100)
        __qtablewidgetitem101 = QTableWidgetItem()
        self.tableSols.setItem(13, 3, __qtablewidgetitem101)
        __qtablewidgetitem102 = QTableWidgetItem()
        self.tableSols.setItem(13, 4, __qtablewidgetitem102)
        __qtablewidgetitem103 = QTableWidgetItem()
        self.tableSols.setItem(13, 5, __qtablewidgetitem103)
        __qtablewidgetitem104 = QTableWidgetItem()
        self.tableSols.setItem(13, 6, __qtablewidgetitem104)
        __qtablewidgetitem105 = QTableWidgetItem()
        self.tableSols.setItem(14, 0, __qtablewidgetitem105)
        __qtablewidgetitem106 = QTableWidgetItem()
        self.tableSols.setItem(14, 1, __qtablewidgetitem106)
        __qtablewidgetitem107 = QTableWidgetItem()
        self.tableSols.setItem(14, 2, __qtablewidgetitem107)
        __qtablewidgetitem108 = QTableWidgetItem()
        self.tableSols.setItem(14, 3, __qtablewidgetitem108)
        __qtablewidgetitem109 = QTableWidgetItem()
        self.tableSols.setItem(14, 4, __qtablewidgetitem109)
        __qtablewidgetitem110 = QTableWidgetItem()
        self.tableSols.setItem(14, 5, __qtablewidgetitem110)
        __qtablewidgetitem111 = QTableWidgetItem()
        self.tableSols.setItem(14, 6, __qtablewidgetitem111)
        __qtablewidgetitem112 = QTableWidgetItem()
        self.tableSols.setItem(15, 0, __qtablewidgetitem112)
        __qtablewidgetitem113 = QTableWidgetItem()
        self.tableSols.setItem(15, 1, __qtablewidgetitem113)
        __qtablewidgetitem114 = QTableWidgetItem()
        self.tableSols.setItem(15, 2, __qtablewidgetitem114)
        __qtablewidgetitem115 = QTableWidgetItem()
        self.tableSols.setItem(15, 3, __qtablewidgetitem115)
        __qtablewidgetitem116 = QTableWidgetItem()
        self.tableSols.setItem(15, 4, __qtablewidgetitem116)
        __qtablewidgetitem117 = QTableWidgetItem()
        self.tableSols.setItem(15, 5, __qtablewidgetitem117)
        __qtablewidgetitem118 = QTableWidgetItem()
        self.tableSols.setItem(15, 6, __qtablewidgetitem118)
        __qtablewidgetitem119 = QTableWidgetItem()
        self.tableSols.setItem(16, 0, __qtablewidgetitem119)
        __qtablewidgetitem120 = QTableWidgetItem()
        self.tableSols.setItem(16, 1, __qtablewidgetitem120)
        __qtablewidgetitem121 = QTableWidgetItem()
        self.tableSols.setItem(16, 2, __qtablewidgetitem121)
        __qtablewidgetitem122 = QTableWidgetItem()
        self.tableSols.setItem(16, 3, __qtablewidgetitem122)
        __qtablewidgetitem123 = QTableWidgetItem()
        self.tableSols.setItem(16, 4, __qtablewidgetitem123)
        __qtablewidgetitem124 = QTableWidgetItem()
        self.tableSols.setItem(16, 5, __qtablewidgetitem124)
        __qtablewidgetitem125 = QTableWidgetItem()
        self.tableSols.setItem(16, 6, __qtablewidgetitem125)
        __qtablewidgetitem126 = QTableWidgetItem()
        self.tableSols.setItem(17, 0, __qtablewidgetitem126)
        __qtablewidgetitem127 = QTableWidgetItem()
        self.tableSols.setItem(17, 1, __qtablewidgetitem127)
        __qtablewidgetitem128 = QTableWidgetItem()
        self.tableSols.setItem(17, 2, __qtablewidgetitem128)
        __qtablewidgetitem129 = QTableWidgetItem()
        self.tableSols.setItem(17, 3, __qtablewidgetitem129)
        __qtablewidgetitem130 = QTableWidgetItem()
        self.tableSols.setItem(17, 4, __qtablewidgetitem130)
        __qtablewidgetitem131 = QTableWidgetItem()
        self.tableSols.setItem(17, 5, __qtablewidgetitem131)
        __qtablewidgetitem132 = QTableWidgetItem()
        self.tableSols.setItem(17, 6, __qtablewidgetitem132)
        __qtablewidgetitem133 = QTableWidgetItem()
        self.tableSols.setItem(18, 0, __qtablewidgetitem133)
        __qtablewidgetitem134 = QTableWidgetItem()
        self.tableSols.setItem(18, 1, __qtablewidgetitem134)
        __qtablewidgetitem135 = QTableWidgetItem()
        self.tableSols.setItem(18, 2, __qtablewidgetitem135)
        __qtablewidgetitem136 = QTableWidgetItem()
        self.tableSols.setItem(18, 3, __qtablewidgetitem136)
        __qtablewidgetitem137 = QTableWidgetItem()
        self.tableSols.setItem(18, 4, __qtablewidgetitem137)
        __qtablewidgetitem138 = QTableWidgetItem()
        self.tableSols.setItem(18, 5, __qtablewidgetitem138)
        __qtablewidgetitem139 = QTableWidgetItem()
        self.tableSols.setItem(18, 6, __qtablewidgetitem139)
        __qtablewidgetitem140 = QTableWidgetItem()
        self.tableSols.setItem(19, 0, __qtablewidgetitem140)
        __qtablewidgetitem141 = QTableWidgetItem()
        self.tableSols.setItem(19, 1, __qtablewidgetitem141)
        __qtablewidgetitem142 = QTableWidgetItem()
        self.tableSols.setItem(19, 2, __qtablewidgetitem142)
        __qtablewidgetitem143 = QTableWidgetItem()
        self.tableSols.setItem(19, 3, __qtablewidgetitem143)
        __qtablewidgetitem144 = QTableWidgetItem()
        self.tableSols.setItem(19, 4, __qtablewidgetitem144)
        __qtablewidgetitem145 = QTableWidgetItem()
        self.tableSols.setItem(19, 5, __qtablewidgetitem145)
        __qtablewidgetitem146 = QTableWidgetItem()
        self.tableSols.setItem(19, 6, __qtablewidgetitem146)
        __qtablewidgetitem147 = QTableWidgetItem()
        self.tableSols.setItem(20, 0, __qtablewidgetitem147)
        __qtablewidgetitem148 = QTableWidgetItem()
        self.tableSols.setItem(20, 1, __qtablewidgetitem148)
        __qtablewidgetitem149 = QTableWidgetItem()
        self.tableSols.setItem(20, 2, __qtablewidgetitem149)
        __qtablewidgetitem150 = QTableWidgetItem()
        self.tableSols.setItem(20, 3, __qtablewidgetitem150)
        __qtablewidgetitem151 = QTableWidgetItem()
        self.tableSols.setItem(20, 4, __qtablewidgetitem151)
        __qtablewidgetitem152 = QTableWidgetItem()
        self.tableSols.setItem(20, 5, __qtablewidgetitem152)
        __qtablewidgetitem153 = QTableWidgetItem()
        self.tableSols.setItem(20, 6, __qtablewidgetitem153)
        __qtablewidgetitem154 = QTableWidgetItem()
        self.tableSols.setItem(21, 0, __qtablewidgetitem154)
        __qtablewidgetitem155 = QTableWidgetItem()
        self.tableSols.setItem(21, 1, __qtablewidgetitem155)
        __qtablewidgetitem156 = QTableWidgetItem()
        self.tableSols.setItem(21, 2, __qtablewidgetitem156)
        __qtablewidgetitem157 = QTableWidgetItem()
        self.tableSols.setItem(21, 3, __qtablewidgetitem157)
        __qtablewidgetitem158 = QTableWidgetItem()
        self.tableSols.setItem(21, 4, __qtablewidgetitem158)
        __qtablewidgetitem159 = QTableWidgetItem()
        self.tableSols.setItem(21, 5, __qtablewidgetitem159)
        __qtablewidgetitem160 = QTableWidgetItem()
        self.tableSols.setItem(21, 6, __qtablewidgetitem160)
        self.tableSols.setObjectName(u"tableSols")
        self.tableSols.setGeometry(QRect(20, 50, 706, 311))
        self.tableSols.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tableSols.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tableSols.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableSols.setGridStyle(Qt.PenStyle.SolidLine)
        self.tableSols.setRowCount(22)
        self.tableSols.horizontalHeader().setCascadingSectionResizes(True)
        self.tableSols.horizontalHeader().setMinimumSectionSize(34)
        self.tableSols.horizontalHeader().setDefaultSectionSize(84)
        self.tableSols.horizontalHeader().setStretchLastSection(True)
        self.tableSols.verticalHeader().setVisible(True)
        self.tableSols.verticalHeader().setCascadingSectionResizes(False)
        self.tableSols.verticalHeader().setMinimumSectionSize(22)
        self.tableSols.verticalHeader().setDefaultSectionSize(22)
        self.labelTitreTableau = QLabel(Dialog)
        self.labelTitreTableau.setObjectName(u"labelTitreTableau")
        self.labelTitreTableau.setGeometry(QRect(143, 10, 431, 21))
        font2 = QFont()
        font2.setPointSize(12)
        font2.setBold(True)
        self.labelTitreTableau.setFont(font2)
        self.labelTitreTableau.setWordWrap(True)
        self.boutonSelectionner = QPushButton(Dialog)
        self.boutonSelectionner.setObjectName(u"boutonSelectionner")
        self.boutonSelectionner.setGeometry(QRect(510, 380, 101, 24))
        self.boutonAnnuler = QPushButton(Dialog)
        self.boutonAnnuler.setObjectName(u"boutonAnnuler")
        self.boutonAnnuler.setGeometry(QRect(630, 380, 101, 24))

        self.retranslateUi(Dialog)

    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(u"Dialog")
        ___qtablewidgetitem = self.tableSols.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(u"Type de sol");
        ___qtablewidgetitem1 = self.tableSols.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(u"C' (kPa)");
        ___qtablewidgetitem2 = self.tableSols.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(u"Cu (kPa)");
        ___qtablewidgetitem3 = self.tableSols.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(u"\ud835\udf11 (\u00b0)");
        ___qtablewidgetitem4 = self.tableSols.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(u"\u03b3 (kN/m\u00b3)");
        ___qtablewidgetitem5 = self.tableSols.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(u"Esol (MPa)");
        ___qtablewidgetitem6 = self.tableSols.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(u"PRE UT (kPa)");

        __sortingEnabled = self.tableSols.isSortingEnabled()
        self.tableSols.setSortingEnabled(False)
        ___qtablewidgetitem7 = self.tableSols.item(0, 0)
        ___qtablewidgetitem7.setText(u"Sable et gravier l\u00e2che");
        ___qtablewidgetitem8 = self.tableSols.item(0, 1)
        ___qtablewidgetitem8.setText(u"0   ");
        ___qtablewidgetitem9 = self.tableSols.item(0, 2)
        ___qtablewidgetitem9.setText(u"-");
        ___qtablewidgetitem10 = self.tableSols.item(0, 3)
        ___qtablewidgetitem10.setText(u"30-35 ");
        ___qtablewidgetitem11 = self.tableSols.item(0, 4)
        ___qtablewidgetitem11.setText(u"17-19 ");
        ___qtablewidgetitem12 = self.tableSols.item(0, 5)
        ___qtablewidgetitem12.setText(u"30");
        ___qtablewidgetitem13 = self.tableSols.item(0, 6)
        ___qtablewidgetitem13.setText(u"100-200");
        ___qtablewidgetitem14 = self.tableSols.item(1, 0)
        ___qtablewidgetitem14.setText(u"Sable et grave moyennement compact");
        ___qtablewidgetitem15 = self.tableSols.item(1, 1)
        ___qtablewidgetitem15.setText(u"0");
        ___qtablewidgetitem16 = self.tableSols.item(1, 2)
        ___qtablewidgetitem16.setText(u"-");
        ___qtablewidgetitem17 = self.tableSols.item(1, 3)
        ___qtablewidgetitem17.setText(u"30-40 ");
        ___qtablewidgetitem18 = self.tableSols.item(1, 4)
        ___qtablewidgetitem18.setText(u"17-20 ");
        ___qtablewidgetitem19 = self.tableSols.item(1, 5)
        ___qtablewidgetitem19.setText(u"150");
        ___qtablewidgetitem20 = self.tableSols.item(1, 6)
        ___qtablewidgetitem20.setText(u"200-300");
        ___qtablewidgetitem21 = self.tableSols.item(2, 0)
        ___qtablewidgetitem21.setText(u"Sable et grave compact");
        ___qtablewidgetitem22 = self.tableSols.item(2, 1)
        ___qtablewidgetitem22.setText(u"0");
        ___qtablewidgetitem23 = self.tableSols.item(2, 2)
        ___qtablewidgetitem23.setText(u"-");
        ___qtablewidgetitem24 = self.tableSols.item(2, 3)
        ___qtablewidgetitem24.setText(u"35-40 ");
        ___qtablewidgetitem25 = self.tableSols.item(2, 4)
        ___qtablewidgetitem25.setText(u"20-22");
        ___qtablewidgetitem26 = self.tableSols.item(2, 5)
        ___qtablewidgetitem26.setText(u"180");
        ___qtablewidgetitem27 = self.tableSols.item(2, 6)
        ___qtablewidgetitem27.setText(u"300-600");
        ___qtablewidgetitem28 = self.tableSols.item(3, 0)
        ___qtablewidgetitem28.setText(u"Sable alluvionaire");
        ___qtablewidgetitem29 = self.tableSols.item(3, 1)
        ___qtablewidgetitem29.setText(u"0-5");
        ___qtablewidgetitem30 = self.tableSols.item(3, 2)
        ___qtablewidgetitem30.setText(u"-");
        ___qtablewidgetitem31 = self.tableSols.item(3, 3)
        ___qtablewidgetitem31.setText(u"24-30 ");
        ___qtablewidgetitem32 = self.tableSols.item(3, 4)
        ___qtablewidgetitem32.setText(u"17.1-21.2");
        ___qtablewidgetitem33 = self.tableSols.item(3, 5)
        ___qtablewidgetitem33.setText(u"30");
        ___qtablewidgetitem34 = self.tableSols.item(3, 6)
        ___qtablewidgetitem34.setText(u"150-250");
        ___qtablewidgetitem35 = self.tableSols.item(4, 0)
        ___qtablewidgetitem35.setText(u"Sable limoneux sec");
        ___qtablewidgetitem36 = self.tableSols.item(4, 1)
        ___qtablewidgetitem36.setText(u"0-5");
        ___qtablewidgetitem37 = self.tableSols.item(4, 2)
        ___qtablewidgetitem37.setText(u"-");
        ___qtablewidgetitem38 = self.tableSols.item(4, 3)
        ___qtablewidgetitem38.setText(u"28-35");
        ___qtablewidgetitem39 = self.tableSols.item(4, 4)
        ___qtablewidgetitem39.setText(u"14-15 ");
        ___qtablewidgetitem40 = self.tableSols.item(4, 5)
        ___qtablewidgetitem40.setText(u"180");
        ___qtablewidgetitem41 = self.tableSols.item(4, 6)
        ___qtablewidgetitem41.setText(u"100-150");
        ___qtablewidgetitem42 = self.tableSols.item(5, 0)
        ___qtablewidgetitem42.setText(u"Sable limoneux humide");
        ___qtablewidgetitem43 = self.tableSols.item(5, 1)
        ___qtablewidgetitem43.setText(u"0");
        ___qtablewidgetitem44 = self.tableSols.item(5, 2)
        ___qtablewidgetitem44.setText(u"-");
        ___qtablewidgetitem45 = self.tableSols.item(5, 3)
        ___qtablewidgetitem45.setText(u"24-30 ");
        ___qtablewidgetitem46 = self.tableSols.item(5, 4)
        ___qtablewidgetitem46.setText(u"20-23.5");
        ___qtablewidgetitem47 = self.tableSols.item(5, 5)
        ___qtablewidgetitem47.setText(u"150");
        ___qtablewidgetitem48 = self.tableSols.item(5, 6)
        ___qtablewidgetitem48.setText(u"75-100");
        ___qtablewidgetitem49 = self.tableSols.item(6, 0)
        ___qtablewidgetitem49.setText(u"Sable limoneux satur\u00e9");
        ___qtablewidgetitem50 = self.tableSols.item(6, 1)
        ___qtablewidgetitem50.setText(u"0");
        ___qtablewidgetitem51 = self.tableSols.item(6, 2)
        ___qtablewidgetitem51.setText(u"-");
        ___qtablewidgetitem52 = self.tableSols.item(6, 3)
        ___qtablewidgetitem52.setText(u"20-28 ");
        ___qtablewidgetitem53 = self.tableSols.item(6, 4)
        ___qtablewidgetitem53.setText(u"22.5-23.5");
        ___qtablewidgetitem54 = self.tableSols.item(6, 5)
        ___qtablewidgetitem54.setText(u"30");
        ___qtablewidgetitem55 = self.tableSols.item(6, 6)
        ___qtablewidgetitem55.setText(u"50-75");
        ___qtablewidgetitem56 = self.tableSols.item(7, 0)
        ___qtablewidgetitem56.setText(u"Sable argileux sec");
        ___qtablewidgetitem57 = self.tableSols.item(7, 1)
        ___qtablewidgetitem57.setText(u"5-15");
        ___qtablewidgetitem58 = self.tableSols.item(7, 2)
        ___qtablewidgetitem58.setText(u"-");
        ___qtablewidgetitem59 = self.tableSols.item(7, 3)
        ___qtablewidgetitem59.setText(u"30-35 ");
        ___qtablewidgetitem60 = self.tableSols.item(7, 4)
        ___qtablewidgetitem60.setText(u"15-17  ");
        ___qtablewidgetitem61 = self.tableSols.item(7, 5)
        ___qtablewidgetitem61.setText(u"150");
        ___qtablewidgetitem62 = self.tableSols.item(7, 6)
        ___qtablewidgetitem62.setText(u"150-200");
        ___qtablewidgetitem63 = self.tableSols.item(8, 0)
        ___qtablewidgetitem63.setText(u"Sable argileux humide");
        ___qtablewidgetitem64 = self.tableSols.item(8, 1)
        ___qtablewidgetitem64.setText(u"2-10");
        ___qtablewidgetitem65 = self.tableSols.item(8, 2)
        ___qtablewidgetitem65.setText(u"-");
        ___qtablewidgetitem66 = self.tableSols.item(8, 3)
        ___qtablewidgetitem66.setText(u"30-35 ");
        ___qtablewidgetitem67 = self.tableSols.item(8, 4)
        ___qtablewidgetitem67.setText(u"17-19 ");
        ___qtablewidgetitem68 = self.tableSols.item(8, 5)
        ___qtablewidgetitem68.setText(u"150");
        ___qtablewidgetitem69 = self.tableSols.item(8, 6)
        ___qtablewidgetitem69.setText(u"100-150");
        ___qtablewidgetitem70 = self.tableSols.item(9, 0)
        ___qtablewidgetitem70.setText(u"Sable argileux satur\u00e9");
        ___qtablewidgetitem71 = self.tableSols.item(9, 1)
        ___qtablewidgetitem71.setText(u"0-5");
        ___qtablewidgetitem72 = self.tableSols.item(9, 2)
        ___qtablewidgetitem72.setText(u"-");
        ___qtablewidgetitem73 = self.tableSols.item(9, 3)
        ___qtablewidgetitem73.setText(u"30");
        ___qtablewidgetitem74 = self.tableSols.item(9, 4)
        ___qtablewidgetitem74.setText(u"10-12");
        ___qtablewidgetitem75 = self.tableSols.item(9, 5)
        ___qtablewidgetitem75.setText(u"30");
        ___qtablewidgetitem76 = self.tableSols.item(9, 6)
        ___qtablewidgetitem76.setText(u"50-100");
        ___qtablewidgetitem77 = self.tableSols.item(10, 0)
        ___qtablewidgetitem77.setText(u"Argile molle");
        ___qtablewidgetitem78 = self.tableSols.item(10, 1)
        ___qtablewidgetitem78.setText(u"5-25");
        ___qtablewidgetitem79 = self.tableSols.item(10, 2)
        ___qtablewidgetitem79.setText(u"10-75");
        ___qtablewidgetitem80 = self.tableSols.item(10, 3)
        ___qtablewidgetitem80.setText(u"25-30");
        ___qtablewidgetitem81 = self.tableSols.item(10, 4)
        ___qtablewidgetitem81.setText(u"16-18 ");
        ___qtablewidgetitem82 = self.tableSols.item(10, 5)
        ___qtablewidgetitem82.setText(u"30");
        ___qtablewidgetitem83 = self.tableSols.item(10, 6)
        ___qtablewidgetitem83.setText(u"50-100");
        ___qtablewidgetitem84 = self.tableSols.item(11, 0)
        ___qtablewidgetitem84.setText(u"Argile raide");
        ___qtablewidgetitem85 = self.tableSols.item(11, 1)
        ___qtablewidgetitem85.setText(u"25-50");
        ___qtablewidgetitem86 = self.tableSols.item(11, 2)
        ___qtablewidgetitem86.setText(u"150-300");
        ___qtablewidgetitem87 = self.tableSols.item(11, 3)
        ___qtablewidgetitem87.setText(u"35-40");
        ___qtablewidgetitem88 = self.tableSols.item(11, 4)
        ___qtablewidgetitem88.setText(u"19-22");
        ___qtablewidgetitem89 = self.tableSols.item(11, 5)
        ___qtablewidgetitem89.setText(u"80");
        ___qtablewidgetitem90 = self.tableSols.item(11, 6)
        ___qtablewidgetitem90.setText(u"200-400");
        ___qtablewidgetitem91 = self.tableSols.item(12, 0)
        ___qtablewidgetitem91.setText(u"Argile vasarde");
        ___qtablewidgetitem92 = self.tableSols.item(12, 1)
        ___qtablewidgetitem92.setText(u"0-10");
        ___qtablewidgetitem93 = self.tableSols.item(12, 2)
        ___qtablewidgetitem93.setText(u"5-75");
        ___qtablewidgetitem94 = self.tableSols.item(12, 3)
        ___qtablewidgetitem94.setText(u"20-25");
        ___qtablewidgetitem95 = self.tableSols.item(12, 4)
        ___qtablewidgetitem95.setText(u"13-15");
        ___qtablewidgetitem96 = self.tableSols.item(12, 5)
        ___qtablewidgetitem96.setText(u"30");
        ___qtablewidgetitem97 = self.tableSols.item(12, 6)
        ___qtablewidgetitem97.setText(u"25-50");
        ___qtablewidgetitem98 = self.tableSols.item(13, 0)
        ___qtablewidgetitem98.setText(u"Limons mous");
        ___qtablewidgetitem99 = self.tableSols.item(13, 1)
        ___qtablewidgetitem99.setText(u"0-10");
        ___qtablewidgetitem100 = self.tableSols.item(13, 2)
        ___qtablewidgetitem100.setText(u"0-75");
        ___qtablewidgetitem101 = self.tableSols.item(13, 3)
        ___qtablewidgetitem101.setText(u"15");
        ___qtablewidgetitem102 = self.tableSols.item(13, 4)
        ___qtablewidgetitem102.setText(u"9-11");
        ___qtablewidgetitem103 = self.tableSols.item(13, 5)
        ___qtablewidgetitem103.setText(u"15");
        ___qtablewidgetitem104 = self.tableSols.item(13, 6)
        ___qtablewidgetitem104.setText(u"50-100");
        ___qtablewidgetitem105 = self.tableSols.item(14, 0)
        ___qtablewidgetitem105.setText(u"Limons fermes");
        ___qtablewidgetitem106 = self.tableSols.item(14, 1)
        ___qtablewidgetitem106.setText(u"10-20");
        ___qtablewidgetitem107 = self.tableSols.item(14, 2)
        ___qtablewidgetitem107.setText(u"75-150");
        ___qtablewidgetitem108 = self.tableSols.item(14, 3)
        ___qtablewidgetitem108.setText(u"25");
        ___qtablewidgetitem109 = self.tableSols.item(14, 4)
        ___qtablewidgetitem109.setText(u"18-20");
        ___qtablewidgetitem110 = self.tableSols.item(14, 5)
        ___qtablewidgetitem110.setText(u"50");
        ___qtablewidgetitem111 = self.tableSols.item(14, 6)
        ___qtablewidgetitem111.setText(u"100-200");
        ___qtablewidgetitem112 = self.tableSols.item(15, 0)
        ___qtablewidgetitem112.setText(u"Limons raides");
        ___qtablewidgetitem113 = self.tableSols.item(15, 1)
        ___qtablewidgetitem113.setText(u"20-40");
        ___qtablewidgetitem114 = self.tableSols.item(15, 2)
        ___qtablewidgetitem114.setText(u"150-300");
        ___qtablewidgetitem115 = self.tableSols.item(15, 3)
        ___qtablewidgetitem115.setText(u"25");
        ___qtablewidgetitem116 = self.tableSols.item(15, 4)
        ___qtablewidgetitem116.setText(u"18-20");
        ___qtablewidgetitem117 = self.tableSols.item(15, 5)
        ___qtablewidgetitem117.setText(u"50");
        ___qtablewidgetitem118 = self.tableSols.item(15, 6)
        ___qtablewidgetitem118.setText(u"200-300");
        ___qtablewidgetitem119 = self.tableSols.item(16, 0)
        ___qtablewidgetitem119.setText(u"Limons tr\u00e8s raides");
        ___qtablewidgetitem120 = self.tableSols.item(16, 1)
        ___qtablewidgetitem120.setText(u"30-50");
        ___qtablewidgetitem121 = self.tableSols.item(16, 2)
        ___qtablewidgetitem121.setText(u"300-");
        ___qtablewidgetitem122 = self.tableSols.item(16, 3)
        ___qtablewidgetitem122.setText(u"25");
        ___qtablewidgetitem123 = self.tableSols.item(16, 4)
        ___qtablewidgetitem123.setText(u"18-20");
        ___qtablewidgetitem124 = self.tableSols.item(16, 5)
        ___qtablewidgetitem124.setText(u"70");
        ___qtablewidgetitem125 = self.tableSols.item(16, 6)
        ___qtablewidgetitem125.setText(u"300-400");
        ___qtablewidgetitem126 = self.tableSols.item(17, 0)
        ___qtablewidgetitem126.setText(u"Marne calcaire");
        ___qtablewidgetitem127 = self.tableSols.item(17, 1)
        ___qtablewidgetitem127.setText(u"25-75");
        ___qtablewidgetitem128 = self.tableSols.item(17, 2)
        ___qtablewidgetitem128.setText(u"-");
        ___qtablewidgetitem129 = self.tableSols.item(17, 3)
        ___qtablewidgetitem129.setText(u"45");
        ___qtablewidgetitem130 = self.tableSols.item(17, 4)
        ___qtablewidgetitem130.setText(u"15-17");
        ___qtablewidgetitem131 = self.tableSols.item(17, 5)
        ___qtablewidgetitem131.setText(u"300");
        ___qtablewidgetitem132 = self.tableSols.item(17, 6)
        ___qtablewidgetitem132.setText(u"75-150");
        ___qtablewidgetitem133 = self.tableSols.item(18, 0)
        ___qtablewidgetitem133.setText(u"Marne argileuse");
        ___qtablewidgetitem134 = self.tableSols.item(18, 1)
        ___qtablewidgetitem134.setText(u"20-50");
        ___qtablewidgetitem135 = self.tableSols.item(18, 2)
        ___qtablewidgetitem135.setText(u"-");
        ___qtablewidgetitem136 = self.tableSols.item(18, 3)
        ___qtablewidgetitem136.setText(u"45");
        ___qtablewidgetitem137 = self.tableSols.item(18, 4)
        ___qtablewidgetitem137.setText(u"17-19");
        ___qtablewidgetitem138 = self.tableSols.item(18, 5)
        ___qtablewidgetitem138.setText(u"55");
        ___qtablewidgetitem139 = self.tableSols.item(18, 6)
        ___qtablewidgetitem139.setText(u"100-200");
        ___qtablewidgetitem140 = self.tableSols.item(19, 0)
        ___qtablewidgetitem140.setText(u"Marne noire");
        ___qtablewidgetitem141 = self.tableSols.item(19, 1)
        ___qtablewidgetitem141.setText(u"10-30");
        ___qtablewidgetitem142 = self.tableSols.item(19, 2)
        ___qtablewidgetitem142.setText(u"-");
        ___qtablewidgetitem143 = self.tableSols.item(19, 3)
        ___qtablewidgetitem143.setText(u"45");
        ___qtablewidgetitem144 = self.tableSols.item(19, 4)
        ___qtablewidgetitem144.setText(u"10-12 ");
        ___qtablewidgetitem145 = self.tableSols.item(19, 5)
        ___qtablewidgetitem145.setText(u"30");
        ___qtablewidgetitem146 = self.tableSols.item(19, 6)
        ___qtablewidgetitem146.setText(u"50-100");
        ___qtablewidgetitem147 = self.tableSols.item(20, 0)
        ___qtablewidgetitem147.setText(u"Roche tendre");
        ___qtablewidgetitem148 = self.tableSols.item(20, 1)
        ___qtablewidgetitem148.setText(u"50-500");
        ___qtablewidgetitem149 = self.tableSols.item(20, 2)
        ___qtablewidgetitem149.setText(u"-");
        ___qtablewidgetitem150 = self.tableSols.item(20, 3)
        ___qtablewidgetitem150.setText(u"45");
        ___qtablewidgetitem151 = self.tableSols.item(20, 4)
        ___qtablewidgetitem151.setText(u"20-23   ");
        ___qtablewidgetitem152 = self.tableSols.item(20, 5)
        ___qtablewidgetitem152.setText(u"160");
        ___qtablewidgetitem153 = self.tableSols.item(20, 6)
        ___qtablewidgetitem153.setText(u"1000-2000");
        ___qtablewidgetitem154 = self.tableSols.item(21, 0)
        ___qtablewidgetitem154.setText(u"Roche dure");
        ___qtablewidgetitem155 = self.tableSols.item(21, 1)
        ___qtablewidgetitem155.setText(u"500-2000");
        ___qtablewidgetitem156 = self.tableSols.item(21, 2)
        ___qtablewidgetitem156.setText(u"-");
        ___qtablewidgetitem157 = self.tableSols.item(21, 3)
        ___qtablewidgetitem157.setText(u"45");
        ___qtablewidgetitem158 = self.tableSols.item(21, 4)
        ___qtablewidgetitem158.setText(u"24-27");
        ___qtablewidgetitem159 = self.tableSols.item(21, 5)
        ___qtablewidgetitem159.setText(u"1000");
        ___qtablewidgetitem160 = self.tableSols.item(21, 6)
        ___qtablewidgetitem160.setText(u"4000-10000");
        self.tableSols.setSortingEnabled(__sortingEnabled)

        self.labelTitreTableau.setText(u"Tableau des caract\u00e9ristiques des diff\u00e9rents types de sols")
        self.boutonSelectionner.setText(u"Selectionner")
        self.boutonAnnuler.setText(u"Annuler")
    # retranslateUi

