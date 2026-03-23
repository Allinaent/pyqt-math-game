from PyQt5.QtWidgets import QApplication, QGridLayout, QWidget, QPushButton, QMainWindow

from pymeg import ExpStruct, ExpGenerator
from pyqt_responsive_label import ResponsiveLabel
from pyqt_rounded_corners_lineedit import RoundedCornersLineEdit
from pyqt_style_setter import StyleSetter
from pyqt_toast import Toast

from .wrong_answer_db import WrongAnswerDB
from .wrong_answer_window import WrongAnswerWindow


class MathGame(QMainWindow):
    def __init__(self):
        super().__init__()
        self._db = WrongAnswerDB()
        self._wrong_answer_window = None
        self.__initUi()

    def __initUi(self):
        self.setWindowTitle('Math Game')

        self.__initProblem()
        self.__mathProblemLbl = ResponsiveLabel(self)
        self.__mathProblemLbl.setAcceptTextChange(True)
        self.__setProblem()

        btn = QPushButton('Try other')
        btn.clicked.connect(self.__setProblem)

        self._wrong_answer_btn = QPushButton('错题本')
        self._wrong_answer_btn.clicked.connect(self._show_wrong_answer_window)

        self.__submitLineEdit = RoundedCornersLineEdit()
        self.__submitLineEdit.returnPressed.connect(self.__submitAnswer)
        self.__submitBtn = QPushButton('Submit')
        self.__submitBtn.clicked.connect(self.__submitAnswer)

        lay = QGridLayout()
        lay.addWidget(self.__mathProblemLbl, 0, 0, 1, 1)
        lay.addWidget(self.__submitLineEdit, 1, 0, 1, 1)
        lay.addWidget(self.__submitBtn, 1, 1, 1, 1)
        lay.addWidget(btn, 0, 1, 1, 1)
        lay.addWidget(self._wrong_answer_btn, 2, 0, 1, 2)

        mainWidget = QWidget()
        mainWidget.setLayout(lay)

        self.setMinimumSize(self.sizeHint())

        self.setCentralWidget(mainWidget)

    def __initProblem(self):
        self.__problem = ExpStruct()
        self.__problem.set_op([ExpStruct.PLUS, ExpStruct.MINUS])
        self.__problem.set_oper_cnt(3)

    def __setProblem(self, question: str = None):
        if question:
            self.__mathProblemLbl.setText(question)
        else:
            ext = self.__getProblem()
            self.__mathProblemLbl.setText(ext)

    def __getProblem(self):
        ext = ExpGenerator.get_problem(self.__problem)
        return ext

    def __submitAnswer(self):
        question = self.__mathProblemLbl.text()
        answer = str(eval(question))
        user_answer = self.__submitLineEdit.text()

        if user_answer == answer:
            toast = Toast(text='Right', duration=2, parent=self)
            toast.show()
        else:
            toast = Toast(text='Wrong', duration=2, parent=self)
            toast.show()
            self._save_wrong_answer(question, user_answer, answer)

        self.__submitLineEdit.clear()
        self.__setProblem()

    def _save_wrong_answer(self, question: str, user_answer: str, correct_answer: str):
        op_type = self._get_op_type(question)
        self._db.add_wrong_answer(question, user_answer, correct_answer, op_type)

    def _get_op_type(self, question: str) -> str:
        if '+' in question and '-' not in question:
            return '加法'
        elif '-' in question and '+' not in question:
            return '减法'
        elif '+' in question and '-' in question:
            return '混合'
        else:
            return '未知'

    def _show_wrong_answer_window(self):
        if self._wrong_answer_window is None:
            self._wrong_answer_window = WrongAnswerWindow(self)
            self._wrong_answer_window.practice_signal.connect(self._practice_wrong_answer)
        self._wrong_answer_window.show()

    def _practice_wrong_answer(self, question: str):
        self.__setProblem(question)
        self.__submitLineEdit.setFocus()


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    mathGame = MathGame()
    StyleSetter.setWindowStyle(mathGame)
    mathGame.show()
    app.exec_()
