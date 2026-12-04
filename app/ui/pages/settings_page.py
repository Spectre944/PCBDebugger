# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'settingPage.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_settingsPage(object):
    def setupUi(self, settingsPage):
        if not settingsPage.objectName():
            settingsPage.setObjectName(u"settingsPage")
        settingsPage.resize(950, 754)
        self.verticalLayout = QVBoxLayout(settingsPage)
        self.verticalLayout.setSpacing(18)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(28, 20, 28, 20)
        self.frame = QFrame(settingsPage)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.NoFrame)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.labelSerialSettingName = QLabel(self.frame)
        self.labelSerialSettingName.setObjectName(u"labelSerialSettingName")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelSerialSettingName.sizePolicy().hasHeightForWidth())
        self.labelSerialSettingName.setSizePolicy(sizePolicy)

        self.verticalLayout_2.addWidget(self.labelSerialSettingName)

        self.frame_3 = QFrame(self.frame)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_3.setProperty(u"card", True)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_3)
        self.verticalLayout_3.setSpacing(10)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(16, 12, 12, 12)
        self.gridLayout = QGridLayout()
        self.gridLayout.setSpacing(5)
        self.gridLayout.setObjectName(u"gridLayout")
        self.pushButton_bt_settings = QPushButton(self.frame_3)
        self.pushButton_bt_settings.setObjectName(u"pushButton_bt_settings")
        sizePolicy.setHeightForWidth(self.pushButton_bt_settings.sizePolicy().hasHeightForWidth())
        self.pushButton_bt_settings.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.pushButton_bt_settings, 0, 4, 1, 1)

        self.label_4 = QLabel(self.frame_3)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.label_3 = QLabel(self.frame_3)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.label = QLabel(self.frame_3)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 0, 1, 1, 1)

        self.label_2 = QLabel(self.frame_3)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.comboBox_bt_port_name = QComboBox(self.frame_3)
        self.comboBox_bt_port_name.setObjectName(u"comboBox_bt_port_name")

        self.gridLayout.addWidget(self.comboBox_bt_port_name, 0, 3, 1, 1)

        self.pushButton_bt_connect = QPushButton(self.frame_3)
        self.pushButton_bt_connect.setObjectName(u"pushButton_bt_connect")

        self.gridLayout.addWidget(self.pushButton_bt_connect, 0, 2, 1, 1)

        self.label_5 = QLabel(self.frame_3)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 4, 0, 1, 1)

        self.comboBox_bt_baudrate = QComboBox(self.frame_3)
        self.comboBox_bt_baudrate.setObjectName(u"comboBox_bt_baudrate")

        self.gridLayout.addWidget(self.comboBox_bt_baudrate, 1, 3, 1, 2)

        self.comboBox_bt_stop_bit = QComboBox(self.frame_3)
        self.comboBox_bt_stop_bit.setObjectName(u"comboBox_bt_stop_bit")

        self.gridLayout.addWidget(self.comboBox_bt_stop_bit, 2, 3, 1, 2)

        self.comboBox_bt_parity = QComboBox(self.frame_3)
        self.comboBox_bt_parity.setObjectName(u"comboBox_bt_parity")

        self.gridLayout.addWidget(self.comboBox_bt_parity, 3, 3, 1, 2)

        self.comboBox_bt_flow_control = QComboBox(self.frame_3)
        self.comboBox_bt_flow_control.setObjectName(u"comboBox_bt_flow_control")

        self.gridLayout.addWidget(self.comboBox_bt_flow_control, 4, 3, 1, 2)


        self.verticalLayout_3.addLayout(self.gridLayout)

        self.line = QFrame(self.frame_3)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_3.addWidget(self.line)

        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setSpacing(5)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.pushButton_rs_settings = QPushButton(self.frame_3)
        self.pushButton_rs_settings.setObjectName(u"pushButton_rs_settings")
        sizePolicy.setHeightForWidth(self.pushButton_rs_settings.sizePolicy().hasHeightForWidth())
        self.pushButton_rs_settings.setSizePolicy(sizePolicy)

        self.gridLayout_2.addWidget(self.pushButton_rs_settings, 0, 4, 1, 1)

        self.label_6 = QLabel(self.frame_3)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout_2.addWidget(self.label_6, 3, 0, 1, 1)

        self.label_7 = QLabel(self.frame_3)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout_2.addWidget(self.label_7, 2, 0, 1, 1)

        self.label_8 = QLabel(self.frame_3)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout_2.addWidget(self.label_8, 0, 0, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_2, 0, 1, 1, 1)

        self.label_9 = QLabel(self.frame_3)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout_2.addWidget(self.label_9, 1, 0, 1, 1)

        self.comboBox_rs_port_name = QComboBox(self.frame_3)
        self.comboBox_rs_port_name.setObjectName(u"comboBox_rs_port_name")

        self.gridLayout_2.addWidget(self.comboBox_rs_port_name, 0, 3, 1, 1)

        self.pushButton_rs_connect = QPushButton(self.frame_3)
        self.pushButton_rs_connect.setObjectName(u"pushButton_rs_connect")

        self.gridLayout_2.addWidget(self.pushButton_rs_connect, 0, 2, 1, 1)

        self.label_10 = QLabel(self.frame_3)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout_2.addWidget(self.label_10, 4, 0, 1, 1)

        self.comboBox_rs_baudrate = QComboBox(self.frame_3)
        self.comboBox_rs_baudrate.setObjectName(u"comboBox_rs_baudrate")

        self.gridLayout_2.addWidget(self.comboBox_rs_baudrate, 1, 3, 1, 2)

        self.comboBox_rs_stop_bit = QComboBox(self.frame_3)
        self.comboBox_rs_stop_bit.setObjectName(u"comboBox_rs_stop_bit")

        self.gridLayout_2.addWidget(self.comboBox_rs_stop_bit, 2, 3, 1, 2)

        self.comboBox_rs_parity = QComboBox(self.frame_3)
        self.comboBox_rs_parity.setObjectName(u"comboBox_rs_parity")

        self.gridLayout_2.addWidget(self.comboBox_rs_parity, 3, 3, 1, 2)

        self.comboBox_rs_flow_control = QComboBox(self.frame_3)
        self.comboBox_rs_flow_control.setObjectName(u"comboBox_rs_flow_control")

        self.gridLayout_2.addWidget(self.comboBox_rs_flow_control, 4, 3, 1, 2)


        self.verticalLayout_3.addLayout(self.gridLayout_2)


        self.verticalLayout_2.addWidget(self.frame_3)


        self.verticalLayout.addWidget(self.frame)

        self.frame_2 = QFrame(settingsPage)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMinimumSize(QSize(0, 0))
        self.frame_2.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_11 = QLabel(self.frame_2)
        self.label_11.setObjectName(u"label_11")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_11.sizePolicy().hasHeightForWidth())
        self.label_11.setSizePolicy(sizePolicy1)

        self.verticalLayout_4.addWidget(self.label_11)

        self.frame_4 = QFrame(self.frame_2)
        self.frame_4.setObjectName(u"frame_4")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.frame_4.sizePolicy().hasHeightForWidth())
        self.frame_4.setSizePolicy(sizePolicy2)
        self.frame_4.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_4.setProperty(u"card", True)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame_4)
        self.verticalLayout_5.setSpacing(10)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(16, 12, 12, 12)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(5)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_12 = QLabel(self.frame_4)
        self.label_12.setObjectName(u"label_12")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.label_12.sizePolicy().hasHeightForWidth())
        self.label_12.setSizePolicy(sizePolicy3)

        self.horizontalLayout.addWidget(self.label_12)

        self.pushButton_kicad_set_path = QPushButton(self.frame_4)
        self.pushButton_kicad_set_path.setObjectName(u"pushButton_kicad_set_path")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.pushButton_kicad_set_path.sizePolicy().hasHeightForWidth())
        self.pushButton_kicad_set_path.setSizePolicy(sizePolicy4)

        self.horizontalLayout.addWidget(self.pushButton_kicad_set_path)


        self.verticalLayout_5.addLayout(self.horizontalLayout)

        self.line_2 = QFrame(self.frame_4)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_5.addWidget(self.line_2)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setSpacing(5)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_13 = QLabel(self.frame_4)
        self.label_13.setObjectName(u"label_13")
        sizePolicy3.setHeightForWidth(self.label_13.sizePolicy().hasHeightForWidth())
        self.label_13.setSizePolicy(sizePolicy3)

        self.horizontalLayout_2.addWidget(self.label_13)

        self.pushButton_set_project_path = QPushButton(self.frame_4)
        self.pushButton_set_project_path.setObjectName(u"pushButton_set_project_path")

        self.horizontalLayout_2.addWidget(self.pushButton_set_project_path)


        self.verticalLayout_5.addLayout(self.horizontalLayout_2)


        self.verticalLayout_4.addWidget(self.frame_4)


        self.verticalLayout.addWidget(self.frame_2)

        self.frame_ui = QFrame(settingsPage)
        self.frame_ui.setObjectName(u"frame_ui")
        self.frame_ui.setFrameShape(QFrame.Shape.NoFrame)
        self.verticalLayout_ui = QVBoxLayout(self.frame_ui)
        self.verticalLayout_ui.setObjectName(u"verticalLayout_ui")
        self.label_ui_title = QLabel(self.frame_ui)
        self.label_ui_title.setObjectName(u"label_ui_title")

        self.verticalLayout_ui.addWidget(self.label_ui_title)

        self.frame_5 = QFrame(self.frame_ui)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_5.setProperty(u"card", True)
        self.horizontalLayout_theme = QHBoxLayout(self.frame_5)
        self.horizontalLayout_theme.setSpacing(10)
        self.horizontalLayout_theme.setObjectName(u"horizontalLayout_theme")
        self.horizontalLayout_theme.setContentsMargins(16, 12, 12, 12)
        self.label_theme = QLabel(self.frame_5)
        self.label_theme.setObjectName(u"label_theme")

        self.horizontalLayout_theme.addWidget(self.label_theme)

        self.horizontalSpacer_theme = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_theme.addItem(self.horizontalSpacer_theme)

        self.comboBox_theme = QComboBox(self.frame_5)
        self.comboBox_theme.setObjectName(u"comboBox_theme")
        self.comboBox_theme.setMinimumSize(QSize(200, 0))

        self.horizontalLayout_theme.addWidget(self.comboBox_theme)


        self.verticalLayout_ui.addWidget(self.frame_5)


        self.verticalLayout.addWidget(self.frame_ui)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(settingsPage)

        QMetaObject.connectSlotsByName(settingsPage)
    # setupUi

    def retranslateUi(self, settingsPage):
        settingsPage.setWindowTitle(QCoreApplication.translate("settingsPage", u"Form", None))
        self.labelSerialSettingName.setProperty(u"role", QCoreApplication.translate("settingsPage", u"sectionTitle", None))
        self.labelSerialSettingName.setText(QCoreApplication.translate("settingsPage", u"\u041f\u041e\u0421\u041b\u0406\u0414\u041e\u0412\u041d\u0406 \u041f\u041e\u0420\u0422\u0418", None))
        self.pushButton_bt_settings.setText(QCoreApplication.translate("settingsPage", u"...", None))
        self.label_4.setText(QCoreApplication.translate("settingsPage", u"Parity", None))
        self.label_3.setText(QCoreApplication.translate("settingsPage", u"Stop Bit", None))
        self.label.setText(QCoreApplication.translate("settingsPage", u"Bluetooth", None))
        self.label_2.setText(QCoreApplication.translate("settingsPage", u"Baudrate", None))
        self.pushButton_bt_connect.setText(QCoreApplication.translate("settingsPage", u"\u041f\u0456\u0434\u043a\u043b\u044e\u0447\u0438\u0442\u0438\u0441\u044c", None))
        self.label_5.setText(QCoreApplication.translate("settingsPage", u"Flow Control", None))
        self.pushButton_rs_settings.setText(QCoreApplication.translate("settingsPage", u"...", None))
        self.label_6.setText(QCoreApplication.translate("settingsPage", u"Parity", None))
        self.label_7.setText(QCoreApplication.translate("settingsPage", u"Stop Bit", None))
        self.label_8.setText(QCoreApplication.translate("settingsPage", u"RS", None))
        self.label_9.setText(QCoreApplication.translate("settingsPage", u"Baudrate", None))
        self.pushButton_rs_connect.setText(QCoreApplication.translate("settingsPage", u"\u041f\u0456\u0434\u043a\u043b\u044e\u0447\u0438\u0442\u0438\u0441\u044c", None))
        self.label_10.setText(QCoreApplication.translate("settingsPage", u"Flow Control", None))
        self.label_11.setProperty(u"role", QCoreApplication.translate("settingsPage", u"sectionTitle", None))
        self.label_11.setText(QCoreApplication.translate("settingsPage", u"KICAD", None))
        self.label_12.setText(QCoreApplication.translate("settingsPage", u"\u0428\u043b\u044f\u0445 \u0434\u043e KiCAD", None))
        self.pushButton_kicad_set_path.setText(QCoreApplication.translate("settingsPage", u"\u0412\u0456\u0434\u043a\u0440\u0438\u0442\u0438", None))
        self.label_13.setText(QCoreApplication.translate("settingsPage", u"\u0428\u043b\u044f\u0445 \u0434\u043e \u0444\u0430\u0439\u043b\u0443 \u043f\u0440\u043e\u0454\u043a\u0442\u0443", None))
        self.pushButton_set_project_path.setText(QCoreApplication.translate("settingsPage", u"\u0412\u0456\u0434\u043a\u0440\u0438\u0442\u0438", None))
        self.label_ui_title.setProperty(u"role", QCoreApplication.translate("settingsPage", u"sectionTitle", None))
        self.label_ui_title.setText(QCoreApplication.translate("settingsPage", u"\u0406\u041d\u0422\u0415\u0420\u0424\u0415\u0419\u0421", None))
        self.label_theme.setText(QCoreApplication.translate("settingsPage", u"\u0422\u0435\u043c\u0430 \u043e\u0444\u043e\u0440\u043c\u043b\u0435\u043d\u043d\u044f", None))
    # retranslateUi

