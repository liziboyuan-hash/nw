# main.py
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE" 
import sys
import subprocess
from PySide6.QtWidgets import QApplication, QMainWindow
from testui import Ui_MainWindow  
from resultshowcaseui import Ui_MainWindow1
import recommend
path=[["./data/理冲1.txt","./data/理冲2.txt","./data/理稳1.txt","./data/理稳2.txt","./data/理保1.txt","./data/理保2.txt"],["./data/文冲1.txt","./data/文冲2.txt","./data/文稳1.txt","./data/文稳2.txt","./data/文保1.txt","./data/文保2.txt"]]
class ResultWindow(QMainWindow):
    def __init__(self,major):
        super().__init__()
        self.ui = Ui_MainWindow1()
        self.ui.setupUi(self)
        self.major = major

        self.qidong(major)
        self.ui.returnButton.clicked.connect(self.back_to_main)

    def qidong(self,major):
        self.information='0'
        #读取并导入结果
        with open(path[major][0], "r", encoding="utf-8") as f1:
            self.chong_1 = f1.read()
        with open(path[major][1], "r", encoding="utf-8") as f4:
            self.chong_2 = f4.read()
        self.ui.label_39.setText(self.chong_1)
        self.ui.label_40.setText(self.chong_2)

        with open(path[major][2], "r", encoding="utf-8") as f2:
            self.wen_1 = f2.read()
        with open(path[major][3], "r", encoding="utf-8") as f5:
            self.wen_2=f5.read()
        self.ui.label_25.setText(self.wen_1)
        self.ui.label_33.setText(self.wen_2)

        with open(path[major][4], "r", encoding="utf-8") as f3:
            self.bao_1 = f3.read()
        with open(path[major][5], "r", encoding="utf-8") as f6:
            self.bao_2=f6.read()
        self.ui.label_31.setText(self.bao_1)
        self.ui.label_34.setText(self.bao_2)

        #with open("wen.txt", "r", encoding="utf-8") as f4:
        self.ui.label_9.setText(self.information)
        #修改数据
        self.ui.pushButton.clicked.connect(self.correctdata)

    def back_to_main(self):
        self.main_win = MainWindow()
        self.main_win.show()
        self.close()

    def correctdata(self):
        zhuanye=self.ui.lineEdit.text()
        nianfen=self.ui.lineEdit_2.text()
        paiming=self.ui.lineEdit_3.text()
        #处理数据
        #with open("wen.txt", "w", encoding="utf-8") as f4:
            #self.information=f4.write()
        current_dir = os.path.dirname(os.path.abspath(__file__))
        updated_script_path = os.path.join(current_dir, 'updated.py')
        result = subprocess.run(
                ['python', updated_script_path], # 命令列表
                capture_output=True, # 捕获标准输出
                text=True, # 将输出作为字符串处理
                timeout=30 # 设置超时，防止卡死
            )
        #updated.predict()
        self.qidong(self.major)


class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        
        # 创建UI实例
        self.ui = Ui_MainWindow()
        
        # 设置UI
        self.ui.setupUi(self)
        
        # 连接信号槽
        self.ui.pushButton.clicked.connect(self.open_result_window)

    def open_result_window(self):
        # 获取输入内容
        text = int(self.ui.lineEdit.text())

        print("输入的成绩是:", text)
        
        #判断选科
        bblb= int(not int(self.ui.radioButton_2.isChecked()))
        print(bblb)
        recommend.recommend(text,bblb)
        #理想高校
        bgyl=self.ui.textEdit.toPlainText()
        print(bgyl)

        # 关闭当前主窗口
        self.close()

        # 打开第二个窗口
        self.result_win = ResultWindow(bblb)
        self.result_win.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())