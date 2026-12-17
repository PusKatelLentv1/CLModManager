# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'CLModManagerGUI.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QPlainTextEdit,
    QPushButton, QSizePolicy, QSpacerItem, QSplitter,
    QTableWidget, QTableWidgetItem, QTextBrowser, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        MainWindow.setMinimumSize(QSize(800, 600))
        font = QFont()
        font.setPointSize(12)
        MainWindow.setFont(font)
        MainWindow.setStyleSheet(u"QToolTip {\n"
"    color: #1a1a1a;\n"
"    background-color: rgba(230, 240, 255, 0.95);\n"
"    border: 1px solid rgba(102, 153, 204, 0.8);\n"
"    padding: 6px;\n"
"    border-radius: 4px;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 16px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 32px;\n"
"    height: 32px;\n"
"}\n"
"\n"
"QCheckBox::indicator:unchecked {\n"
"    image: url(assets/icons/checkbox_unchecked.png);\n"
"}\n"
"\n"
"QCheckBox::indicator:unchecked:hover {\n"
"    image: url(assets/icons/checkbox_unchecked_hover.png);\n"
"}\n"
"\n"
"QCheckBox::indicator:unchecked:pressed {\n"
"    image: url(assets/icons/checkbox_unchecked_pressed.png);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    image: url(assets/icons/checkbox_checked.png);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked:hover {\n"
"    image: url(assets/icons/checkbox_checked_hover.png);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked:pressed {\n"
"    image: url(assets/icons/checkbox_checked_pressed.png);\n"
"}\n"
"QSpinBox {\n"
""
                        "    background-color: rgba(121, 253, 255, 0.95);\n"
"    border: 2px solid rgba(102, 153, 204, 0.8);\n"
"    border-radius: 4px;\n"
"    padding-left: 6px;\n"
"    padding-right: 6px;\n"
"    color: #1a1a1a;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QSpinBox:hover {\n"
"    border: 2px solid rgba(68, 136, 187, 0.9);\n"
"}\n"
"\n"
"QSpinBox:focus {\n"
"    border: 2px solid rgba(51, 102, 153, 1.0);\n"
"}\n"
"\n"
"/* \u041a\u043d\u043e\u043f\u043a\u0438 \u0441\u0442\u0440\u0435\u043b\u043e\u043a */\n"
"QSpinBox::up-button, QSpinBox::down-button {\n"
"    subcontrol-origin: border;\n"
"    width: 18px;\n"
"    border: 2px solid rgba(85, 176, 255, 0.9);\n"
"    background-color: rgba(165, 255, 210, 0.9);\n"
"}\n"
"\n"
"QSpinBox::up-button {\n"
"    subcontrol-position: top right;\n"
"    border-top-left-radius: 3px;\n"
"    border-top-right-radius: 3px;\n"
"    border-bottom: none;\n"
"}\n"
"\n"
"QSpinBox::down-button {\n"
"    subcontrol-position: bottom right;\n"
"    border-bott"
                        "om-left-radius: 3px;\n"
"    border-bottom-right-radius: 3px;\n"
"    border-top: none;\n"
"}\n"
"\n"
"QSpinBox::up-button:hover, QSpinBox::down-button:hover {\n"
"    background-color: rgba(200, 225, 250, 0.95);\n"
"    border: 2px solid rgba(68, 136, 187, 0.9);\n"
"}\n"
"\n"
"QSpinBox::up-button:pressed, QSpinBox::down-button:pressed {\n"
"    background-color: rgba(170, 205, 240, 0.95);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"QSpinBox::up-arrow {\n"
"    image: url(assets/icons/arrow_up.png);\n"
"    width: 18px;\n"
"    height: 18px;\n"
"}\n"
"\n"
"QSpinBox::down-arrow {\n"
"    image: url(assets/icons/arrow_down.png);\n"
"    width: 18px;\n"
"    height: 18px;\n"
"}\n"
"\n"
"QTableWidget, QTextEdit, QPlainTextEdit {\n"
"    background: transparent;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"        stop:0.57 rgba(174, 238, 200, 153),\n"
"        stop:0.79 rgba(22, 124, 168, 133));\n"
"    color: #000000;\n"
""
                        "    padding: 6px;\n"
"    border: 1px solid rgba(80, 130, 180, 0.4);\n"
"    border-radius: 3px;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 12px;\n"
"    font-weight: bold;\n"
"}\n"
"")
        MainWindow.setIconSize(QSize(24, 24))
        MainWindow.setAnimated(True)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 153),\n"
"    stop:0.79 rgba(22, 124, 168, 133));")
        self.horizontalLayout_12 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_12.setSpacing(0)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.topLayout = QVBoxLayout()
        self.topLayout.setSpacing(0)
        self.topLayout.setObjectName(u"topLayout")
        self.headerWidget = QWidget(self.centralwidget)
        self.headerWidget.setObjectName(u"headerWidget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.headerWidget.sizePolicy().hasHeightForWidth())
        self.headerWidget.setSizePolicy(sizePolicy)
        self.headerWidget.setMinimumSize(QSize(800, 70))
        self.headerWidget.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 120),\n"
"    stop:0.79 rgba(22, 124, 168,105));\n"
"")
        self.verticalLayout_11 = QVBoxLayout(self.headerWidget)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.iconLabel = QLabel(self.headerWidget)
        self.iconLabel.setObjectName(u"iconLabel")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.iconLabel.sizePolicy().hasHeightForWidth())
        self.iconLabel.setSizePolicy(sizePolicy1)
        self.iconLabel.setMinimumSize(QSize(50, 50))
        self.iconLabel.setMaximumSize(QSize(50, 50))
        self.iconLabel.setPixmap(QPixmap(u"icons/Ship.ico"))
        self.iconLabel.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.iconLabel)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.nameLabel = QLabel(self.headerWidget)
        self.nameLabel.setObjectName(u"nameLabel")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.nameLabel.sizePolicy().hasHeightForWidth())
        self.nameLabel.setSizePolicy(sizePolicy2)
        font1 = QFont()
        font1.setFamilies([u"Monotype Corsiva"])
        font1.setPointSize(22)
        font1.setBold(True)
        font1.setItalic(True)
        self.nameLabel.setFont(font1)
        self.nameLabel.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 0),\n"
"    stop:0.79 rgba(22, 124, 168, 0));\n"
"")

        self.verticalLayout.addWidget(self.nameLabel)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(10)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.versusLabel = QLabel(self.headerWidget)
        self.versusLabel.setObjectName(u"versusLabel")
        sizePolicy1.setHeightForWidth(self.versusLabel.sizePolicy().hasHeightForWidth())
        self.versusLabel.setSizePolicy(sizePolicy1)
        self.versusLabel.setMinimumSize(QSize(0, 14))
        font2 = QFont()
        font2.setFamilies([u"Monotype Corsiva"])
        font2.setPointSize(12)
        font2.setItalic(True)
        self.versusLabel.setFont(font2)

        self.horizontalLayout.addWidget(self.versusLabel)

        self.nikLabel = QLabel(self.headerWidget)
        self.nikLabel.setObjectName(u"nikLabel")
        sizePolicy1.setHeightForWidth(self.nikLabel.sizePolicy().hasHeightForWidth())
        self.nikLabel.setSizePolicy(sizePolicy1)
        self.nikLabel.setMinimumSize(QSize(0, 14))
        self.nikLabel.setFont(font2)

        self.horizontalLayout.addWidget(self.nikLabel)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.horizontalLayout_3.addLayout(self.verticalLayout)

        self.horizontalSpacer = QSpacerItem(188, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer)

        self.btnLang = QPushButton(self.headerWidget)
        self.btnLang.setObjectName(u"btnLang")
        sizePolicy1.setHeightForWidth(self.btnLang.sizePolicy().hasHeightForWidth())
        self.btnLang.setSizePolicy(sizePolicy1)
        self.btnLang.setMinimumSize(QSize(40, 30))
        self.btnLang.setMaximumSize(QSize(40, 30))
        fontLang = QFont()
        fontLang.setFamilies([u"Garamond"])
        fontLang.setPointSize(12)
        fontLang.setBold(True)
        self.btnLang.setFont(fontLang)
        self.btnLang.setStyleSheet(u"QPushButton {\n"
"    color: black;\n"
"    background-color: rgba(255, 255, 255, 30);\n"
"    border: 1px solid rgba(0, 0, 0, 70);\n"
"    border-radius: 7px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 50);\n"
"    border: 1px solid rgba(0, 0, 0, 100);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 15);\n"
"    border: 1px solid rgba(0, 0, 0, 40);\n"
"}\n"
"")

        self.horizontalLayout_3.addWidget(self.btnLang)

        self.pushButton_2 = QPushButton(self.headerWidget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        sizePolicy1.setHeightForWidth(self.pushButton_2.sizePolicy().hasHeightForWidth())
        self.pushButton_2.setSizePolicy(sizePolicy1)
        self.pushButton_2.setMinimumSize(QSize(70, 30))
        font3 = QFont()
        font3.setFamilies([u"Garamond"])
        font3.setPointSize(12)
        font3.setBold(True)
        font3.setItalic(False)
        self.pushButton_2.setFont(font3)
        self.pushButton_2.setStyleSheet(u"QPushButton {\n"
"    color: black;\n"
"    background-color: rgba(255, 255, 255, 30);\n"
"    border: 1px solid rgba(0, 0, 0, 70);\n"
"    border-radius: 7px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 50);\n"
"    border: 1px solid rgba(0, 0, 0, 100);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 15);\n"
"    border: 1px solid rgba(0, 0, 0, 40);\n"
"}\n"
"")

        self.horizontalLayout_3.addWidget(self.pushButton_2)

        self.pushButton = QPushButton(self.headerWidget)
        self.pushButton.setObjectName(u"pushButton")
        sizePolicy1.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy1)
        self.pushButton.setMinimumSize(QSize(70, 30))
        font4 = QFont()
        font4.setFamilies([u"Garamond"])
        font4.setPointSize(12)
        font4.setBold(True)
        self.pushButton.setFont(font4)
        self.pushButton.setStyleSheet(u"QPushButton {\n"
"    color: black;\n"
"    background-color: rgba(255, 255, 255, 30);\n"
"    border: 1px solid rgba(0, 0, 0, 70);\n"
"    border-radius: 7px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 50);\n"
"    border: 1px solid rgba(0, 0, 0, 100);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 15);\n"
"    border: 1px solid rgba(0, 0, 0, 40);\n"
"}")

        self.horizontalLayout_3.addWidget(self.pushButton)


        self.verticalLayout_11.addLayout(self.horizontalLayout_3)


        self.topLayout.addWidget(self.headerWidget)

        self.gamePathWidget = QWidget(self.centralwidget)
        self.gamePathWidget.setObjectName(u"gamePathWidget")
        sizePolicy.setHeightForWidth(self.gamePathWidget.sizePolicy().hasHeightForWidth())
        self.gamePathWidget.setSizePolicy(sizePolicy)
        self.gamePathWidget.setMinimumSize(QSize(800, 60))
        self.gamePathWidget.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 120),\n"
"    stop:0.79 rgba(22, 124, 168, 105));\n"
"")
        self.verticalLayout_2 = QVBoxLayout(self.gamePathWidget)
        self.verticalLayout_2.setSpacing(4)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(9, 5, 12, 5)
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, -1, -1, 0)
        self.labelPathCaption = QLabel(self.gamePathWidget)
        self.labelPathCaption.setObjectName(u"labelPathCaption")
        font5 = QFont()
        font5.setFamilies([u"Garamond"])
        font5.setPointSize(14)
        font5.setBold(True)
        self.labelPathCaption.setFont(font5)
        self.labelPathCaption.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 0),\n"
"    stop:0.79 rgba(22, 124, 168, 0));\n"
"")

        self.horizontalLayout_2.addWidget(self.labelPathCaption)

        self.lineGamePath = QLineEdit(self.gamePathWidget)
        self.lineGamePath.setObjectName(u"lineGamePath")
        self.lineGamePath.setFont(font5)

        self.horizontalLayout_2.addWidget(self.lineGamePath)

        self.btnBrowse = QPushButton(self.gamePathWidget)
        self.btnBrowse.setObjectName(u"btnBrowse")
        sizePolicy1.setHeightForWidth(self.btnBrowse.sizePolicy().hasHeightForWidth())
        self.btnBrowse.setSizePolicy(sizePolicy1)
        self.btnBrowse.setMinimumSize(QSize(0, 30))
        self.btnBrowse.setFont(font5)
        self.btnBrowse.setStyleSheet(u"QPushButton {\n"
"    color: black;\n"
"    background-color: rgba(255, 255, 255, 30);\n"
"    border: 1px solid rgba(0, 0, 0, 70);\n"
"    border-radius: 7px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 50);\n"
"    border: 1px solid rgba(0, 0, 0, 100);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 15);\n"
"    border: 1px solid rgba(0, 0, 0, 40);\n"
"}\n"
"")

        self.horizontalLayout_2.addWidget(self.btnBrowse)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.labelGameStatus = QLabel(self.gamePathWidget)
        self.labelGameStatus.setObjectName(u"labelGameStatus")
        self.labelGameStatus.setStyleSheet(u"font-size: 12px;\n"
"")
        self.labelGameStatus.setWordWrap(True)

        self.verticalLayout_2.addWidget(self.labelGameStatus)


        self.topLayout.addWidget(self.gamePathWidget)


        self.verticalLayout_10.addLayout(self.topLayout)

        self.splitter_2 = QSplitter(self.centralwidget)
        self.splitter_2.setObjectName(u"splitter_2")
        self.splitter_2.setStyleSheet(u"QSplitter::handle {\n"
"background-color: rgb(3, 175, 255);\n"
"}\n"
"")
        self.splitter_2.setFrameShape(QFrame.Shape.Box)
        self.splitter_2.setLineWidth(1)
        self.splitter_2.setOrientation(Qt.Orientation.Horizontal)
        self.splitter_2.setHandleWidth(5)
        self.modsWidget = QWidget(self.splitter_2)
        self.modsWidget.setObjectName(u"modsWidget")
        self.modsWidget.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 153),\n"
"    stop:0.79 rgba(22, 124, 168, 133));")
        self.horizontalLayout_9 = QHBoxLayout(self.modsWidget)
        self.horizontalLayout_9.setSpacing(6)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(5, 0, 5, 5)
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.tableMods = QTableWidget(self.modsWidget)
        if (self.tableMods.columnCount() < 3):
            self.tableMods.setColumnCount(3)
        font6 = QFont()
        font6.setPointSize(10)
        font6.setBold(True)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setFont(font6)
        self.tableMods.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setFont(font6)
        self.tableMods.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setFont(font6)
        self.tableMods.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableMods.setObjectName(u"tableMods")
        self.tableMods.setFont(font)
        self.tableMods.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.tableMods.setAlternatingRowColors(False)
        self.tableMods.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tableMods.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableMods.setShowGrid(False)
        self.tableMods.setColumnCount(3)
        self.tableMods.horizontalHeader().setDefaultSectionSize(90)
        self.tableMods.horizontalHeader().setStretchLastSection(True)
        self.tableMods.verticalHeader().setVisible(False)

        self.verticalLayout_4.addWidget(self.tableMods)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.labelInstaledCaption = QLabel(self.modsWidget)
        self.labelInstaledCaption.setObjectName(u"labelInstaledCaption")
        font7 = QFont()
        font7.setPointSize(10)
        self.labelInstaledCaption.setFont(font7)
        self.labelInstaledCaption.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 0),\n"
"    stop:0.79 rgba(22, 124, 168, 0));\n"
"")

        self.verticalLayout_3.addWidget(self.labelInstaledCaption)

        self.labelInstaledCount = QLabel(self.modsWidget)
        self.labelInstaledCount.setObjectName(u"labelInstaledCount")
        self.labelInstaledCount.setMinimumSize(QSize(30, 0))
        self.labelInstaledCount.setFont(font7)
        self.labelInstaledCount.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 0),\n"
"    stop:0.79 rgba(22, 124, 168, 0));\n"
"")
        self.labelInstaledCount.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.labelInstaledCount)


        self.horizontalLayout_4.addLayout(self.verticalLayout_3)

        self.btnResetAll = QPushButton(self.modsWidget)
        self.btnResetAll.setObjectName(u"btnResetAll")
        sizePolicy1.setHeightForWidth(self.btnResetAll.sizePolicy().hasHeightForWidth())
        self.btnResetAll.setSizePolicy(sizePolicy1)
        self.btnResetAll.setMinimumSize(QSize(0, 40))
        self.btnResetAll.setFont(font4)
        self.btnResetAll.setStyleSheet(u"QPushButton {\n"
"    color: black;\n"
"    background-color: rgba(255, 255, 255, 30);\n"
"    border: 1px solid rgba(0, 0, 0, 70);\n"
"    border-radius: 7px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 50);\n"
"    border: 1px solid rgba(0, 0, 0, 100);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 15);\n"
"    border: 1px solid rgba(0, 0, 0, 40);\n"
"}\n"
"")

        self.horizontalLayout_4.addWidget(self.btnResetAll)

        self.pushButton_3 = QPushButton(self.modsWidget)
        self.pushButton_3.setObjectName(u"pushButton_3")
        sizePolicy1.setHeightForWidth(self.pushButton_3.sizePolicy().hasHeightForWidth())
        self.pushButton_3.setSizePolicy(sizePolicy1)
        self.pushButton_3.setMinimumSize(QSize(80, 40))
        self.pushButton_3.setFont(font4)
        self.pushButton_3.setStyleSheet(u"QPushButton {\n"
"    color: black;\n"
"    background-color: rgba(255, 255, 255, 30);\n"
"    border: 1px solid rgba(0, 0, 0, 70);\n"
"    border-radius: 7px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 50);\n"
"    border: 1px solid rgba(0, 0, 0, 100);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 15);\n"
"    border: 1px solid rgba(0, 0, 0, 40);\n"
"}\n"
"")

        self.horizontalLayout_4.addWidget(self.pushButton_3)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_2)


        self.verticalLayout_4.addLayout(self.horizontalLayout_4)


        self.horizontalLayout_9.addLayout(self.verticalLayout_4)

        self.splitter_2.addWidget(self.modsWidget)
        self.splitter = QSplitter(self.splitter_2)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setMinimumSize(QSize(0, 0))
        self.splitter.setStyleSheet(u"QSplitter::handle {\n"
"background-color: rgb(3, 175, 255);\n"
"}\n"
"")
        self.splitter.setFrameShape(QFrame.Shape.Box)
        self.splitter.setFrameShadow(QFrame.Shadow.Plain)
        self.splitter.setLineWidth(0)
        self.splitter.setMidLineWidth(0)
        self.splitter.setOrientation(Qt.Orientation.Vertical)
        self.splitter.setHandleWidth(5)
        self.logsWidget = QWidget(self.splitter)
        self.logsWidget.setObjectName(u"logsWidget")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.logsWidget.sizePolicy().hasHeightForWidth())
        self.logsWidget.setSizePolicy(sizePolicy3)
        self.logsWidget.setStyleSheet(u"")
        self.horizontalLayout_8 = QHBoxLayout(self.logsWidget)
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(5, 0, 12, 5)
        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.labelLogsTitle = QLabel(self.logsWidget)
        self.labelLogsTitle.setObjectName(u"labelLogsTitle")
        font8 = QFont()
        font8.setFamilies([u"Segoe UI"])
        font8.setPointSize(10)
        font8.setBold(True)
        self.labelLogsTitle.setFont(font8)
        self.labelLogsTitle.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 30),\n"
"    stop:0.79 rgba(22, 124, 168, 30));\n"
"")
        self.labelLogsTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.labelLogsTitle)

        self.textLog = QPlainTextEdit(self.logsWidget)
        self.textLog.setObjectName(u"textLog")
        font9 = QFont()
        font9.setPointSize(11)
        self.textLog.setFont(font9)
        self.textLog.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 15),\n"
"    stop:0.79 rgba(22, 124, 168, 13));\n"
"")
        self.textLog.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.textLog.setReadOnly(True)

        self.verticalLayout_5.addWidget(self.textLog)


        self.verticalLayout_6.addLayout(self.verticalLayout_5)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.controlsWidget = QVBoxLayout()
        self.controlsWidget.setObjectName(u"controlsWidget")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.chkVerbose = QCheckBox(self.logsWidget)
        self.chkVerbose.setObjectName(u"chkVerbose")
        font10 = QFont()
        font10.setBold(True)
        self.chkVerbose.setFont(font10)
        self.chkVerbose.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 0),\n"
"    stop:0.79 rgba(22, 124, 168, 0));\n"
"")

        self.horizontalLayout_5.addWidget(self.chkVerbose)

        self.chkClear = QCheckBox(self.logsWidget)
        self.chkClear.setObjectName(u"chkClear")
        self.chkClear.setFont(font10)
        self.chkClear.setStyleSheet(u"background: qradialgradient(cx:0.5, cy:0.5, radius:1,\n"
"    stop:0.57 rgba(174, 238, 200, 0),\n"
"    stop:0.79 rgba(22, 124, 168, 0));\n"
"")

        self.horizontalLayout_5.addWidget(self.chkClear)


        self.controlsWidget.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.pushButton_4 = QPushButton(self.logsWidget)
        self.pushButton_4.setObjectName(u"pushButton_4")
        sizePolicy1.setHeightForWidth(self.pushButton_4.sizePolicy().hasHeightForWidth())
        self.pushButton_4.setSizePolicy(sizePolicy1)
        self.pushButton_4.setMinimumSize(QSize(90, 20))
        self.pushButton_4.setFont(font10)
        self.pushButton_4.setStyleSheet(u"QPushButton {\n"
"    color: black;\n"
"    background-color: rgba(255, 255, 255, 30);\n"
"    border: 1px solid rgba(0, 0, 0, 70);\n"
"    border-radius: 7px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 50);\n"
"    border: 1px solid rgba(0, 0, 0, 100);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 15);\n"
"    border: 1px solid rgba(0, 0, 0, 40);\n"
"}\n"
"")

        self.horizontalLayout_6.addWidget(self.pushButton_4)

        self.pushButton_5 = QPushButton(self.logsWidget)
        self.pushButton_5.setObjectName(u"pushButton_5")
        sizePolicy1.setHeightForWidth(self.pushButton_5.sizePolicy().hasHeightForWidth())
        self.pushButton_5.setSizePolicy(sizePolicy1)
        self.pushButton_5.setMinimumSize(QSize(90, 20))
        self.pushButton_5.setFont(font10)
        self.pushButton_5.setStyleSheet(u"QPushButton {\n"
"    color: black;\n"
"    background-color: rgba(255, 255, 255, 30);\n"
"    border: 1px solid rgba(0, 0, 0, 70);\n"
"    border-radius: 7px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 50);\n"
"    border: 1px solid rgba(0, 0, 0, 100);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 15);\n"
"    border: 1px solid rgba(0, 0, 0, 40);\n"
"}\n"
"")

        self.horizontalLayout_6.addWidget(self.pushButton_5)


        self.controlsWidget.addLayout(self.horizontalLayout_6)


        self.horizontalLayout_7.addLayout(self.controlsWidget)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_3)


        self.verticalLayout_6.addLayout(self.horizontalLayout_7)


        self.horizontalLayout_8.addLayout(self.verticalLayout_6)

        self.splitter.addWidget(self.logsWidget)
        self.infoWidget = QWidget(self.splitter)
        self.infoWidget.setObjectName(u"infoWidget")
        self.infoWidget.setStyleSheet(u"")
        self.verticalLayout_9 = QVBoxLayout(self.infoWidget)
        self.verticalLayout_9.setSpacing(6)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(5, 5, 12, 5)
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.labelInfoTitle = QLabel(self.infoWidget)
        self.labelInfoTitle.setObjectName(u"labelInfoTitle")
        self.labelInfoTitle.setFont(font6)
        self.labelInfoTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_7.addWidget(self.labelInfoTitle)

        self.infoTextBrowser = QTextBrowser(self.infoWidget)
        self.infoTextBrowser.setObjectName(u"infoTextBrowser")
        self.infoTextBrowser.setFont(font)
        self.infoTextBrowser.setOpenExternalLinks(True)
        self.infoTextBrowser.setLineWrapMode(QTextBrowser.LineWrapMode.WidgetWidth)

        self.verticalLayout_7.addWidget(self.infoTextBrowser)

        self.verticalLayout_8.addLayout(self.verticalLayout_7)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setSpacing(0)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setSpacing(6)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.pushButton_6 = QPushButton(self.infoWidget)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setFont(font4)
        self.pushButton_6.setStyleSheet(u"QPushButton {\n"
        "    color: black;\n"
        "    background-color: rgba(255, 255, 255, 30);\n"
        "    border: 1px solid rgba(0, 0, 0, 70);\n"
        "    border-radius: 7px;\n"
        "}\n"
        "QPushButton:hover {\n"
        "    background-color: rgba(255, 255, 255, 50);\n"
        "    border: 1px solid rgba(0, 0, 0, 100);\n"
        "}\n"
        "QPushButton:pressed {\n"
        "    background-color: rgba(255, 255, 255, 15);\n"
        "    border: 1px solid rgba(0, 0, 0, 40);\n"
        "}\n"
        "")

        self.horizontalLayout_10.addWidget(self.pushButton_6)

        self.horizontalLayout_11.addLayout(self.horizontalLayout_10)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_4)

        self.verticalLayout_8.addLayout(self.horizontalLayout_11)

        self.verticalLayout_9.addLayout(self.verticalLayout_8)

        self.splitter.addWidget(self.infoWidget)
        self.splitter_2.addWidget(self.splitter)

        self.verticalLayout_10.addWidget(self.splitter_2)


        self.horizontalLayout_12.addLayout(self.verticalLayout_10)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.iconLabel.setText("")
        self.nameLabel.setText(QCoreApplication.translate("MainWindow", u"Caribbean Legend Mod Manager", None))
        self.versusLabel.setText(QCoreApplication.translate("MainWindow", u"v1.42", None))
        self.nikLabel.setText(QCoreApplication.translate("MainWindow", u"(by PusKatelLentv1)", None))
        self.btnLang.setText(QCoreApplication.translate("MainWindow", u"Ru", None))        
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Update", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"About", None))
        self.labelPathCaption.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0443\u0442\u044c \u043a \u0438\u0433\u0440\u0435", None))
        self.lineGamePath.setPlaceholderText(QCoreApplication.translate("MainWindow", u"C:\\Games\\Caribbean Legend", None))
        self.btnBrowse.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u043f\u0430\u043f\u043a\u0443", None))
        self.labelGameStatus.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        ___qtablewidgetitem = self.tableMods.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0442\u0430\u0442\u0443\u0441", None))
        ___qtablewidgetitem1 = self.tableMods.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u0438\u043e\u0440\u0438\u0442\u0435\u0442", None))
        ___qtablewidgetitem2 = self.tableMods.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u043c\u043e\u0434\u043e\u0432", None))
        self.labelInstaledCaption.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0441\u0442\u0430\u043d\u043e\u0432\u043b\u0435\u043d\u043d\u043e", None))
        self.labelInstaledCount.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.btnResetAll.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0431\u0440\u043e\u0441\n"
"\u0432\u0441\u0435\u0445 \u043c\u043e\u0434\u043e\u0432", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c\n"
"\u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.labelLogsTitle.setText(QCoreApplication.translate("MainWindow", u"\u041b\u043e\u0433\u0438", None))
        self.chkVerbose.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0434\u0440\u043e\u0431\u043d\u044b\u0439 \u043b\u043e\u0433", None))
        self.chkClear.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0447\u0438\u0449\u0430\u0442\u044c \u043f\u0440\u0438\n"
"\u0443\u0441\u0442\u0430\u043d\u043e\u0432\u043a\u0435", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u043b\u043e\u0433", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0447\u0438\u0441\u0442\u0438\u0442\u044c \u043b\u043e\u0433", None))
        self.labelInfoTitle.setText(QCoreApplication.translate("MainWindow", u"Информация о моде", None))
        self.pushButton_6.setText(QCoreApplication.translate("MainWindow", u"Открыть в окне", None))
    # retranslateUi

