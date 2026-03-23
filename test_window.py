import sys
from PyQt5.QtWidgets import QApplication
from pyqt_math_game.wrong_answer_db import WrongAnswerDB
from pyqt_math_game.wrong_answer_window import WrongAnswerWindow

db = WrongAnswerDB()
db.clear_all_wrong_answers()
db.add_wrong_answer('1 + 2 + 3', '5', '6', '加法')
db.add_wrong_answer('10 - 3 - 2', '4', '5', '减法')
db.add_wrong_answer('5 + 3 - 2', '7', '6', '混合')

print('=== 测试错题本窗口 ===')
print('已添加3条测试错题记录')
print('窗口即将打开，请测试以下功能:')
print('1. 查看错题列表')
print('2. 点击"重练此题"按钮')
print('3. 点击"删除此题"按钮')
print('4. 点击"清空错题本"按钮')
print('5. 点击"刷新"按钮')

app = QApplication(sys.argv)
window = WrongAnswerWindow()

def on_practice(question):
    print(f'收到重练信号: {question}')

window.practice_signal.connect(on_practice)
window.show()

print('窗口已打开，请手动测试...')
sys.exit(app.exec_())
