import sys
import hashlib
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_HashWindow(object):
    def setupUi(self, HashWindow):
        HashWindow.setObjectName("HashWindow")
        HashWindow.resize(800, 500)
        
        self.centralwidget = QtWidgets.QWidget(HashWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # Sử dụng QVBoxLayout cho toàn bộ màn hình
        self.main_layout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(15)
        
        # Tiêu đề
        self.label_title = QtWidgets.QLabel(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(24)
        font.setBold(True)
        self.label_title.setFont(font)
        self.label_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_title.setObjectName("label_title")
        self.main_layout.addWidget(self.label_title)
        
        # Font cho các label và nút
        font_label = QtGui.QFont()
        font_label.setPointSize(12)
        font_btn = QtGui.QFont()
        font_btn.setPointSize(12)
        
        # Phần Nhập liệu
        self.label_input = QtWidgets.QLabel(self.centralwidget)
        self.label_input.setFont(font_label)
        self.label_input.setObjectName("label_input")
        self.main_layout.addWidget(self.label_input)
        
        self.text_input = QtWidgets.QTextEdit(self.centralwidget)
        self.text_input.setMinimumHeight(100)
        self.text_input.setObjectName("text_input")
        self.main_layout.addWidget(self.text_input)
        
        # Khu vực chọn thuật toán và nút bấm (QHBoxLayout)
        self.algo_layout = QtWidgets.QHBoxLayout()
        self.algo_layout.setSpacing(15)
        
        self.label_algo = QtWidgets.QLabel(self.centralwidget)
        self.label_algo.setFont(font_label)
        self.label_algo.setObjectName("label_algo")
        self.algo_layout.addWidget(self.label_algo)
        
        self.combo_algo = QtWidgets.QComboBox(self.centralwidget)
        self.combo_algo.setFont(font_label)
        self.combo_algo.addItems(["MD5", "SHA-256", "SHA-3_256", "BLAKE2b"])
        self.combo_algo.setObjectName("combo_algo")
        self.algo_layout.addWidget(self.combo_algo)
        
        self.btn_hash = QtWidgets.QPushButton(self.centralwidget)
        self.btn_hash.setFont(font_btn)
        self.btn_hash.setMinimumHeight(35)
        self.btn_hash.setObjectName("btn_hash")
        self.algo_layout.addWidget(self.btn_hash)
        
        # Đẩy phần còn lại sang trái để nút bấm không bị kéo giãn quá mức
        spacer = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.algo_layout.addItem(spacer)
        
        self.main_layout.addLayout(self.algo_layout)
        
        # Hiển thị kết quả
        self.label_output = QtWidgets.QLabel(self.centralwidget)
        self.label_output.setFont(font_label)
        self.label_output.setObjectName("label_output")
        self.main_layout.addWidget(self.label_output)
        
        self.text_output = QtWidgets.QTextEdit(self.centralwidget)
        self.text_output.setMinimumHeight(100)
        self.text_output.setReadOnly(True)
        self.text_output.setObjectName("text_output")
        self.main_layout.addWidget(self.text_output)
        
        HashWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(HashWindow)
        QtCore.QMetaObject.connectSlotsByName(HashWindow)
        
        # Kết nối sự kiện
        self.btn_hash.clicked.connect(self.generate_hash)

    def retranslateUi(self, HashWindow):
        _translate = QtCore.QCoreApplication.translate
        HashWindow.setWindowTitle(_translate("HashWindow", "Hash Generator UI"))
        self.label_title.setText(_translate("HashWindow", "HASH GENERATOR"))
        self.label_input.setText(_translate("HashWindow", "Input Data:"))
        self.label_algo.setText(_translate("HashWindow", "Algorithm:"))
        self.btn_hash.setText(_translate("HashWindow", "Generate Hash"))
        self.label_output.setText(_translate("HashWindow", "Hash Output:"))

    def generate_hash(self):
        input_data = self.text_input.toPlainText().encode('utf-8')
        algo = self.combo_algo.currentText()
        
        if not input_data:
            QtWidgets.QMessageBox.warning(None, "Warning", "Please enter input data.")
            return
            
        try:
            if algo == "MD5":
                hash_val = hashlib.md5(input_data).hexdigest()
            elif algo == "SHA-256":
                hash_val = hashlib.sha256(input_data).hexdigest()
            elif algo == "SHA-3_256":
                hash_val = hashlib.sha3_256(input_data).hexdigest()
            elif algo == "BLAKE2b":
                hash_val = hashlib.blake2b(input_data, digest_size=64).hexdigest()
            else:
                hash_val = "Unknown algorithm."
                
            self.text_output.setPlainText(hash_val)
        except Exception as e:
            self.text_output.setPlainText(f"Error: {str(e)}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_HashWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
