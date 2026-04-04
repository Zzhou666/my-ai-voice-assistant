from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtMultimediaWidgets import QVideoWidget


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1367, 825)  # 调整窗口大小以适应视频显示
        Form.setMinimumSize(QtCore.QSize(1367, 825))  # 设置最小尺寸
        Form.setMaximumSize(QtCore.QSize(1367, 825))  # 设置最大尺寸

        # 视频显示组件
        self.video_widget = QVideoWidget(Form)
        self.video_widget.setGeometry(QtCore.QRect(20, 40, 850, 680))  # 调整位置和大小
        self.video_widget.setStyleSheet("""
                    QVideoWidget {
                        background-color: #2C3E50;
                        border-radius: 10px;
                        border: 2px solid #3498DB;
                    }
                """)
        self.video_widget.setObjectName("video_widget")

        # 视频进度条
        self.progress_bar = QtWidgets.QSlider(Form)
        self.progress_bar.setGeometry(QtCore.QRect(20, 730, 850, 20))
        self.progress_bar.setOrientation(QtCore.Qt.Horizontal)
        self.progress_bar.setObjectName("progress_bar")
        self.progress_bar.setStyleSheet("""
            QSlider::groove:horizontal {
                border: 1px solid #999999;
                height: 8px;
                background: #CCCCCC;
                margin: 2px 0;
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #3498DB, stop:1 #2980B9);
                border: 1px solid #5c5c5c;
                width: 18px;
                margin: -5px 0;
                border-radius: 8px;
            }
        """)

        # 音量控制组件
        self.volume_label = QtWidgets.QLabel(Form)
        self.volume_label.setGeometry(QtCore.QRect(650, 760, 40, 20))
        self.volume_label.setText("音量")
        self.volume_label.setStyleSheet("color: #333; font-size: 12px;")

        self.volume_slider = QtWidgets.QSlider(Form)
        self.volume_slider.setGeometry(QtCore.QRect(690, 760, 180, 20))
        self.volume_slider.setOrientation(QtCore.Qt.Horizontal)
        self.volume_slider.setObjectName("volume_slider")
        self.volume_slider.setMaximum(100)
        self.volume_slider.setValue(70)  # 默认音量70%
        self.volume_slider.setStyleSheet("""
            QSlider::groove:horizontal {
                border: 1px solid #999999;
                height: 6px;
                background: #CCCCCC;
                margin: 2px 0;
                border-radius: 3px;
            }
            QSlider::handle:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #3498DB, stop:1 #2980B9);
                border: 1px solid #5c5c5c;
                width: 14px;
                margin: -4px 0;
                border-radius: 6px;
            }
        """)

        # 文本框样式
        text_style = """
            QTextEdit {
                background-color: #F8F9FA;
                border-radius: 8px;
                padding: 10px;
                border: 1px solid #DDDDDD;
                font-family: "微软雅黑";
                font-size: 12px;
            }
            QTextEdit:focus {
                border: 1px solid #3498DB;
            }
        """

        # 现有文本框和按钮
        self.text_1 = QtWidgets.QTextEdit(Form)
        self.text_1.setGeometry(QtCore.QRect(970, 40, 341, 581))
        self.text_1.setStyleSheet(text_style)
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(10)
        self.text_1.setFont(font)
        self.text_1.setObjectName("text_1")

        self.text_2 = QtWidgets.QTextEdit(Form)
        self.text_2.setGeometry(QtCore.QRect(970, 640, 341, 61))
        self.text_2.setStyleSheet(text_style)
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(11)
        self.text_2.setFont(font)
        self.text_2.setDocumentTitle("")
        self.text_2.setObjectName("text_2")

        self.but_1 = QtWidgets.QPushButton(Form)
        self.but_1.setGeometry(QtCore.QRect(980, 720, 141, 51))
        self.but_1.setObjectName("but_1")
        self.but_2 = QtWidgets.QPushButton(Form)
        self.but_2.setGeometry(QtCore.QRect(1190, 720, 111, 51))
        self.but_2.setObjectName("but_2")

        # 播放控制按钮
        self.play_btn = QtWidgets.QPushButton("播放", Form)
        self.play_btn.setGeometry(QtCore.QRect(120, 760, 100, 41))  # 调整位置
        self.stop_btn = QtWidgets.QPushButton("停止", Form)
        self.stop_btn.setGeometry(QtCore.QRect(320, 760, 100, 41))  # 调整位置
        self.open_btn = QtWidgets.QPushButton("打开视频", Form)
        self.open_btn.setGeometry(QtCore.QRect(520, 760, 100, 41))  # 调整位置

        # 按钮样式
        button_style = """
            QPushButton {
                background-color: #3498DB;
                color: white;
                border-radius: 5px;
                padding: 8px 16px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980B9;
            }
            QPushButton:pressed {
                background-color: #1D6FA3;
            }
        """
        self.play_btn.setStyleSheet(button_style)
        self.stop_btn.setStyleSheet(button_style)
        self.open_btn.setStyleSheet(button_style)
        self.but_1.setStyleSheet(button_style)
        self.but_2.setStyleSheet(button_style)

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "教育辅助系统"))
        self.text_2.setPlaceholderText(_translate("Form", "点击此处，输入想说的话"))
        self.but_1.setText(_translate("Form", "文本发送"))
        self.but_2.setText(_translate("Form", "语音输入"))
