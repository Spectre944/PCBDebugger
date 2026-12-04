# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainWindow.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QProgressBar, QPushButton,
    QSizePolicy, QSpacerItem, QSplitter, QTextEdit,
    QTreeView, QVBoxLayout, QWidget)

class Ui_mainPage(object):
    def setupUi(self, mainPage):
        if not mainPage.objectName():
            mainPage.setObjectName(u"mainPage")
        mainPage.resize(1280, 760)
        self.gridLayout = QVBoxLayout(mainPage)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(12, 12, 12, 8)
        self.splitter = QSplitter(mainPage)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Orientation.Horizontal)
        self.splitter.setChildrenCollapsible(False)
        self.splitter.setHandleWidth(10)
        self.leftPanel = QWidget(self.splitter)
        self.leftPanel.setObjectName(u"leftPanel")
        self.verticalLayout_left = QVBoxLayout(self.leftPanel)
        self.verticalLayout_left.setSpacing(10)
        self.verticalLayout_left.setObjectName(u"verticalLayout_left")
        self.verticalLayout_left.setContentsMargins(0, 0, 0, 0)
        self.treeViewTaskList = QTreeView(self.leftPanel)
        self.treeViewTaskList.setObjectName(u"treeViewTaskList")
        self.treeViewTaskList.setMinimumSize(QSize(420, 0))

        self.verticalLayout_left.addWidget(self.treeViewTaskList)

        self.frameInfo = QFrame(self.leftPanel)
        self.frameInfo.setObjectName(u"frameInfo")
        self.frameInfo.setFrameShape(QFrame.Shape.NoFrame)
        self.frameInfo.setProperty(u"card", True)
        self.verticalLayout = QVBoxLayout(self.frameInfo)
        self.verticalLayout.setSpacing(8)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(14, 12, 14, 12)
        self.label_infoTitle = QLabel(self.frameInfo)
        self.label_infoTitle.setObjectName(u"label_infoTitle")

        self.verticalLayout.addWidget(self.label_infoTitle)

        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setHorizontalSpacing(14)
        self.gridLayout_2.setVerticalSpacing(6)
        self.label = QLabel(self.frameInfo)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_2.addWidget(self.label, 0, 0, 1, 1)

        self.label_description = QLabel(self.frameInfo)
        self.label_description.setObjectName(u"label_description")
        self.label_description.setWordWrap(True)
        self.label_description.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.label_description.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        self.gridLayout_2.addWidget(self.label_description, 0, 1, 1, 1)

        self.label_2 = QLabel(self.frameInfo)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_2.addWidget(self.label_2, 1, 0, 1, 1)

        self.label_hint = QLabel(self.frameInfo)
        self.label_hint.setObjectName(u"label_hint")
        self.label_hint.setWordWrap(True)
        self.label_hint.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.label_hint.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        self.gridLayout_2.addWidget(self.label_hint, 1, 1, 1, 1)

        self.gridLayout_2.setColumnStretch(1, 1)

        self.verticalLayout.addLayout(self.gridLayout_2)

        self.line_2 = QFrame(self.frameInfo)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line_2)

        self.label_objSelect = QLabel(self.frameInfo)
        self.label_objSelect.setObjectName(u"label_objSelect")
        self.label_objSelect.setWordWrap(True)

        self.verticalLayout.addWidget(self.label_objSelect)


        self.verticalLayout_left.addWidget(self.frameInfo)

        self.splitter.addWidget(self.leftPanel)
        self.rightPanel = QWidget(self.splitter)
        self.rightPanel.setObjectName(u"rightPanel")
        self.verticalLayout_3 = QVBoxLayout(self.rightPanel)
        self.verticalLayout_3.setSpacing(10)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.rightPanel)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.NoFrame)
        self.frame.setProperty(u"card", True)
        self.verticalLayout_2 = QVBoxLayout(self.frame)
        self.verticalLayout_2.setSpacing(10)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(14, 12, 14, 14)
        self.horizontalLayout_title = QHBoxLayout()
        self.horizontalLayout_title.setObjectName(u"horizontalLayout_title")
        self.label_7 = QLabel(self.frame)
        self.label_7.setObjectName(u"label_7")

        self.horizontalLayout_title.addWidget(self.label_7)

        self.horizontalSpacer_title = QSpacerItem(10, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_title.addItem(self.horizontalSpacer_title)

        self.label_debugStatus = QLabel(self.frame)
        self.label_debugStatus.setObjectName(u"label_debugStatus")

        self.horizontalLayout_title.addWidget(self.label_debugStatus)


        self.verticalLayout_2.addLayout(self.horizontalLayout_title)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(8)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pushButtonDebugStartStop = QPushButton(self.frame)
        self.pushButtonDebugStartStop.setObjectName(u"pushButtonDebugStartStop")
        self.pushButtonDebugStartStop.setMinimumSize(QSize(0, 36))
        self.pushButtonDebugStartStop.setIconSize(QSize(16, 16))
        self.pushButtonDebugStartStop.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout.addWidget(self.pushButtonDebugStartStop)

        self.pushButtonDebugNextStep = QPushButton(self.frame)
        self.pushButtonDebugNextStep.setObjectName(u"pushButtonDebugNextStep")
        self.pushButtonDebugNextStep.setMinimumSize(QSize(0, 36))
        self.pushButtonDebugNextStep.setIconSize(QSize(16, 16))
        self.pushButtonDebugNextStep.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout.addWidget(self.pushButtonDebugNextStep)

        self.pushButtonDebugRestart = QPushButton(self.frame)
        self.pushButtonDebugRestart.setObjectName(u"pushButtonDebugRestart")
        self.pushButtonDebugRestart.setMinimumSize(QSize(0, 36))
        self.pushButtonDebugRestart.setIconSize(QSize(16, 16))
        self.pushButtonDebugRestart.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout.addWidget(self.pushButtonDebugRestart)

        self.pushButtonDebugStop = QPushButton(self.frame)
        self.pushButtonDebugStop.setObjectName(u"pushButtonDebugStop")
        self.pushButtonDebugStop.setMinimumSize(QSize(0, 36))
        self.pushButtonDebugStop.setIconSize(QSize(16, 16))
        self.pushButtonDebugStop.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout.addWidget(self.pushButtonDebugStop)

        self.horizontalSpacer_buttons = QSpacerItem(10, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_buttons)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.line_3 = QFrame(self.frame)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line_3)

        self.horizontalLayout_progress = QHBoxLayout()
        self.horizontalLayout_progress.setObjectName(u"horizontalLayout_progress")
        self.label_5 = QLabel(self.frame)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_progress.addWidget(self.label_5)

        self.horizontalSpacer_progress = QSpacerItem(10, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_progress.addItem(self.horizontalSpacer_progress)

        self.label_debugOverallInfo = QLabel(self.frame)
        self.label_debugOverallInfo.setObjectName(u"label_debugOverallInfo")

        self.horizontalLayout_progress.addWidget(self.label_debugOverallInfo)


        self.verticalLayout_2.addLayout(self.horizontalLayout_progress)

        self.progressBar_debug = QProgressBar(self.frame)
        self.progressBar_debug.setObjectName(u"progressBar_debug")
        self.progressBar_debug.setValue(0)
        self.progressBar_debug.setTextVisible(False)

        self.verticalLayout_2.addWidget(self.progressBar_debug)

        self.label_debugHint = QLabel(self.frame)
        self.label_debugHint.setObjectName(u"label_debugHint")
        self.label_debugHint.setWordWrap(True)

        self.verticalLayout_2.addWidget(self.label_debugHint)


        self.verticalLayout_3.addWidget(self.frame)

        self.frameLog = QFrame(self.rightPanel)
        self.frameLog.setObjectName(u"frameLog")
        self.frameLog.setFrameShape(QFrame.Shape.NoFrame)
        self.frameLog.setProperty(u"card", True)
        self.verticalLayout_log = QVBoxLayout(self.frameLog)
        self.verticalLayout_log.setSpacing(8)
        self.verticalLayout_log.setObjectName(u"verticalLayout_log")
        self.verticalLayout_log.setContentsMargins(14, 10, 10, 10)
        self.horizontalLayout_log = QHBoxLayout()
        self.horizontalLayout_log.setObjectName(u"horizontalLayout_log")
        self.label_logTitle = QLabel(self.frameLog)
        self.label_logTitle.setObjectName(u"label_logTitle")

        self.horizontalLayout_log.addWidget(self.label_logTitle)

        self.horizontalSpacer_log = QSpacerItem(10, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_log.addItem(self.horizontalSpacer_log)

        self.pushButtonClearLog = QPushButton(self.frameLog)
        self.pushButtonClearLog.setObjectName(u"pushButtonClearLog")
        self.pushButtonClearLog.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_log.addWidget(self.pushButtonClearLog)


        self.verticalLayout_log.addLayout(self.horizontalLayout_log)

        self.textEditLog = QTextEdit(self.frameLog)
        self.textEditLog.setObjectName(u"textEditLog")
        self.textEditLog.setReadOnly(True)
        self.textEditLog.setTabChangesFocus(True)
        self.textEditLog.setLineWrapMode(QTextEdit.LineWrapMode.NoWrap)

        self.verticalLayout_log.addWidget(self.textEditLog)


        self.verticalLayout_3.addWidget(self.frameLog)

        self.splitter.addWidget(self.rightPanel)

        self.gridLayout.addWidget(self.splitter)


        self.retranslateUi(mainPage)

        QMetaObject.connectSlotsByName(mainPage)
    # setupUi

    def retranslateUi(self, mainPage):
        mainPage.setWindowTitle(QCoreApplication.translate("mainPage", u"MainPage", None))
        self.label_infoTitle.setText(QCoreApplication.translate("mainPage", u"\u041e\u0411\u0420\u0410\u041d\u0418\u0419 \u041a\u0420\u041e\u041a", None))
        self.label_infoTitle.setProperty(u"role", QCoreApplication.translate("mainPage", u"sectionTitle", None))
        self.label.setText(QCoreApplication.translate("mainPage", u"\u041e\u043f\u0438\u0441:", None))
        self.label.setProperty(u"role", QCoreApplication.translate("mainPage", u"caption", None))
        self.label_description.setText(QCoreApplication.translate("mainPage", u"-", None))
        self.label_2.setText(QCoreApplication.translate("mainPage", u"\u041f\u0456\u0434\u043a\u0430\u0437\u043a\u0430:", None))
        self.label_2.setProperty(u"role", QCoreApplication.translate("mainPage", u"caption", None))
        self.label_hint.setText(QCoreApplication.translate("mainPage", u"-", None))
        self.label_objSelect.setText(QCoreApplication.translate("mainPage", u"\u041e\u0431\u0440\u0430\u043d\u043e nets: -", None))
        self.label_objSelect.setProperty(u"role", QCoreApplication.translate("mainPage", u"caption", None))
        self.label_7.setText(QCoreApplication.translate("mainPage", u"\u041a\u0415\u0420\u0423\u0412\u0410\u041d\u041d\u042f", None))
        self.label_7.setProperty(u"role", QCoreApplication.translate("mainPage", u"sectionTitle", None))
        self.label_debugStatus.setText(QCoreApplication.translate("mainPage", u"-", None))
        self.pushButtonDebugStartStop.setText(QCoreApplication.translate("mainPage", u" \u0421\u0442\u0430\u0440\u0442", None))
#if QT_CONFIG(tooltip)
        self.pushButtonDebugStartStop.setToolTip(QCoreApplication.translate("mainPage", u"\u0421\u0442\u0430\u0440\u0442 / \u041f\u0430\u0443\u0437\u0430 (F5)", None))
#endif // QT_CONFIG(tooltip)
        self.pushButtonDebugStartStop.setProperty(u"variant", QCoreApplication.translate("mainPage", u"primary", None))
        self.pushButtonDebugNextStep.setText(QCoreApplication.translate("mainPage", u" \u041a\u0440\u043e\u043a", None))
#if QT_CONFIG(tooltip)
        self.pushButtonDebugNextStep.setToolTip(QCoreApplication.translate("mainPage", u"\u041d\u0430\u0441\u0442\u0443\u043f\u043d\u0438\u0439 \u043a\u0440\u043e\u043a (F10)", None))
#endif // QT_CONFIG(tooltip)
        self.pushButtonDebugRestart.setText(QCoreApplication.translate("mainPage", u" \u0420\u0435\u0441\u0442\u0430\u0440\u0442", None))
#if QT_CONFIG(tooltip)
        self.pushButtonDebugRestart.setToolTip(QCoreApplication.translate("mainPage", u"\u041f\u0435\u0440\u0435\u0437\u0430\u043f\u0443\u0441\u0442\u0438\u0442\u0438 \u0441\u0446\u0435\u043d\u0430\u0440\u0456\u0439 (Ctrl+Shift+F5)", None))
#endif // QT_CONFIG(tooltip)
        self.pushButtonDebugStop.setText(QCoreApplication.translate("mainPage", u" \u0421\u0442\u043e\u043f", None))
#if QT_CONFIG(tooltip)
        self.pushButtonDebugStop.setToolTip(QCoreApplication.translate("mainPage", u"\u0417\u0443\u043f\u0438\u043d\u0438\u0442\u0438 \u0434\u0435\u0431\u0430\u0433 (Shift+F5)", None))
#endif // QT_CONFIG(tooltip)
        self.pushButtonDebugStop.setProperty(u"variant", QCoreApplication.translate("mainPage", u"danger", None))
        self.label_5.setText(QCoreApplication.translate("mainPage", u"\u041f\u0440\u043e\u0439\u0434\u0435\u043d\u043e", None))
        self.label_5.setProperty(u"role", QCoreApplication.translate("mainPage", u"caption", None))
        self.label_debugOverallInfo.setText(QCoreApplication.translate("mainPage", u"-", None))
        self.label_debugHint.setText(QCoreApplication.translate("mainPage", u"-", None))
        self.label_debugHint.setProperty(u"role", QCoreApplication.translate("mainPage", u"hint", None))
        self.label_logTitle.setText(QCoreApplication.translate("mainPage", u"\u0416\u0423\u0420\u041d\u0410\u041b", None))
        self.label_logTitle.setProperty(u"role", QCoreApplication.translate("mainPage", u"sectionTitle", None))
        self.pushButtonClearLog.setText(QCoreApplication.translate("mainPage", u" \u041e\u0447\u0438\u0441\u0442\u0438\u0442\u0438", None))
#if QT_CONFIG(tooltip)
        self.pushButtonClearLog.setToolTip(QCoreApplication.translate("mainPage", u"\u041e\u0447\u0438\u0441\u0442\u0438\u0442\u0438 \u0436\u0443\u0440\u043d\u0430\u043b", None))
#endif // QT_CONFIG(tooltip)
        self.pushButtonClearLog.setProperty(u"variant", QCoreApplication.translate("mainPage", u"ghost", None))
        self.textEditLog.setPlaceholderText(QCoreApplication.translate("mainPage", u"\u0422\u0443\u0442 \u0437'\u044f\u0432\u043b\u044f\u0442\u0438\u043c\u0443\u0442\u044c\u0441\u044f \u043f\u043e\u0432\u0456\u0434\u043e\u043c\u043b\u0435\u043d\u043d\u044f \u043f\u0435\u0440\u0435\u0432\u0456\u0440\u043a\u0438", None))
    # retranslateUi

