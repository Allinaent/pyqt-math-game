from PyQt5.QtWidgets import QApplication, QGridLayout, QWidget, QPushButton, QMainWindow, QLineEdit

from pymeg import ExpStruct, ExpGenerator
from pyqt_responsive_label import ResponsiveLabel
from pyqt_style_setter import StyleSetter
from pyqt_toast import Toast

from .mathErrorDB import MathErrorDB
from .mathErrorBookWidget import MathErrorBookWidget


class MathGame(QMainWindow):
    def __init__(self):
        super().__init__()
        self.__errorDB = MathErrorDB()  # 初始化错题数据库
        self.__initUi()

    def __initUi(self):
        self.setWindowTitle('Math Game')

        self.__initProblem()
        self.__mathProblemLbl = ResponsiveLabel(self)
        self.__mathProblemLbl.setAcceptTextChange(True)
        self.__setProblem()

        btn = QPushButton('换一题')
        btn.clicked.connect(self.__setProblem)
        self.__submitLineEdit = QLineEdit()
        self.__submitLineEdit.returnPressed.connect(self.__submitAnswer)
        self.__submitBtn = QPushButton('提交')
        self.__submitBtn.clicked.connect(self.__submitAnswer)

        # 错题本按钮
        self.__errorBookBtn = QPushButton('错题本')
        self.__errorBookBtn.clicked.connect(self.__showErrorBook)

        lay = QGridLayout()
        lay.addWidget(self.__mathProblemLbl, 0, 0, 1, 2)
        lay.addWidget(self.__submitLineEdit, 1, 0, 1, 1)
        lay.addWidget(self.__submitBtn, 1, 1, 1, 1)
        lay.addWidget(btn, 2, 0, 1, 1)
        lay.addWidget(self.__errorBookBtn, 2, 1, 1, 1)

        mainWidget = QWidget()
        mainWidget.setLayout(lay)

        self.setMinimumSize(self.sizeHint())

        self.setCentralWidget(mainWidget)

    def __initProblem(self):
        self.__problem = ExpStruct()
        self.__problem.set_op([ExpStruct.PLUS, ExpStruct.MINUS])
        self.__problem.set_oper_cnt(3)

    def __setProblem(self):
        ext = self.__getProblem()
        self.__mathProblemLbl.setText(ext)

    def __submitAnswer(self):
        problem = self.__mathProblemLbl.text()
        user_answer = self.__submitLineEdit.text()
        
        # 移除等号（如果有的话），以便计算答案
        expr = problem
        if expr.endswith('='):
            expr = expr[:-1].strip()
        correct_answer = str(eval(expr))

        if user_answer == correct_answer:
            toast = Toast(text='正确！', duration=2, parent=self)
            toast.show()
        else:
            toast = Toast(text='错误！', duration=2, parent=self)
            toast.show()
            # 记录错题
            operator_type = self.__getOperatorType(problem)
            self.__errorDB.insert_error(problem, user_answer, correct_answer, operator_type)

        self.__submitLineEdit.clear()
        self.__setProblem()

    def __getOperatorType(self, problem):
        """获取题目中的运算类型"""
        if '+' in problem:
            return '+'
        elif '-' in problem:
            return '-'
        elif '×' in problem or '*' in problem:
            return '×'
        elif '÷' in problem or '/' in problem:
            return '÷'
        else:
            return '混合'

    def __showErrorBook(self):
        """显示错题本窗口"""
        self.__errorBookWidget = MathErrorBookWidget()
        self.__errorBookWidget.redo_problem.connect(self.__setRedoProblem)
        self.__errorBookWidget.show()

    def __setRedoProblem(self, problem):
        """设置要重新练习的错题"""
        # 移除等号（如果有的话），因为 ExpGenerator 生成的题目可能不带等号
        if problem.endswith('='):
            problem = problem[:-1].strip()
        self.__mathProblemLbl.setText(problem)

    def __getProblem(self):
        ext = ExpGenerator.get_problem(self.__problem)
        return ext


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    mathGame = MathGame()
    StyleSetter.setWindowStyle(mathGame)
    mathGame.show()
    app.exec_()
