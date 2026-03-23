from PyQt5.QtWidgets import QApplication, QGridLayout, QWidget, QPushButton, QMainWindow

from pymeg import ExpStruct, ExpGenerator
from pyqt_responsive_label import ResponsiveLabel
from pyqt_rounded_corners_lineedit import RoundedCornersLineEdit
from pyqt_style_setter import StyleSetter
from pyqt_toast import Toast

# 导入错题本相关模块（使用相对导入）
from .mistakeBook import MistakeBook
from .mistakeBookWindow import MistakeBookWindow


class MathGame(QMainWindow):
    def __init__(self):
        super().__init__()
        # 初始化错题本
        self.__mistake_book = MistakeBook()
        # 错题本窗口引用
        self.__mistake_window = None
        self.__initUi()

    def __initUi(self):
        self.setWindowTitle('Math Game')

        self.__initProblem()
        self.__mathProblemLbl = ResponsiveLabel(self)
        self.__mathProblemLbl.setAcceptTextChange(True)
        self.__setProblem()

        # 换一题按钮
        btn = QPushButton('Try other')
        btn.clicked.connect(self.__setProblem)
        
        # 提交答案输入框和按钮
        self.__submitLineEdit = RoundedCornersLineEdit()
        self.__submitLineEdit.returnPressed.connect(self.__submitAnswer)
        self.__submitBtn = QPushButton('Submit')
        self.__submitBtn.clicked.connect(self.__submitAnswer)
        
        # 错题本按钮 - 新增功能
        self.__mistakeBookBtn = QPushButton('错题本')
        self.__mistakeBookBtn.setToolTip('查看和管理错题记录')
        self.__mistakeBookBtn.clicked.connect(self.__openMistakeBook)

        lay = QGridLayout()
        lay.addWidget(self.__mathProblemLbl, 0, 0, 1, 2)
        lay.addWidget(self.__submitLineEdit, 1, 0, 1, 1)
        lay.addWidget(self.__submitBtn, 1, 1, 1, 1)
        lay.addWidget(btn, 0, 2, 1, 1)
        # 添加错题本按钮到布局
        lay.addWidget(self.__mistakeBookBtn, 1, 2, 1, 1)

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
    
    def __setSpecificProblem(self, question: str):
        """
        设置指定的题目（用于错题重练）
        
        Args:
            question: 题目内容
        """
        self.__mathProblemLbl.setText(question)

    def __submitAnswer(self):
        """提交答案处理"""
        # 获取当前题目和正确答案
        current_question = self.__mathProblemLbl.text()
        correct_answer = str(eval(current_question))
        user_answer = self.__submitLineEdit.text()
        
        if user_answer == correct_answer:
            # 答对了
            toast = Toast(text='Right', duration=2, parent=self)
            toast.show()
        else:
            # 答错了 - 记录到错题本
            toast = Toast(text='Wrong', duration=2, parent=self)
            toast.show()
            
            # 自动记录错题
            self.__recordMistake(current_question, user_answer, correct_answer)
        
        self.__submitLineEdit.clear()
        self.__setProblem()
    
    def __recordMistake(self, question: str, user_answer: str, correct_answer: str):
        """
        记录错题到错题本
        
        Args:
            question: 题目内容
            user_answer: 用户答案
            correct_answer: 正确答案
        """
        # 根据题目内容判断运算类型
        operation_type = self.__getOperationType(question)
        
        # 保存到数据库
        success = self.__mistake_book.add_mistake(
            question=question,
            user_answer=user_answer,
            correct_answer=correct_answer,
            operation_type=operation_type
        )
        
        if success:
            print(f"已记录错题: {question}")
    
    def __getOperationType(self, question: str) -> str:
        """
        根据题目内容判断运算类型
        
        Args:
            question: 题目内容
        
        Returns:
            str: 运算类型描述
        """
        operations = []
        if '+' in question:
            operations.append('加法')
        if '-' in question:
            operations.append('减法')
        if '*' in question:
            operations.append('乘法')
        if '/' in question:
            operations.append('除法')
        
        return '+'.join(operations) if operations else '混合运算'
    
    def __openMistakeBook(self):
        """打开错题本窗口"""
        # 如果窗口已存在且未关闭，则显示并刷新
        if self.__mistake_window is not None and self.__mistake_window.isVisible():
            self.__mistake_window.refresh()
            self.__mistake_window.raise_()
            self.__mistake_window.activateWindow()
        else:
            # 创建新窗口
            self.__mistake_window = MistakeBookWindow(self)
            # 连接重练信号
            self.__mistake_window.practice_mistake.connect(self.__onPracticeMistake)
            self.__mistake_window.show()
    
    def __onPracticeMistake(self, question: str):
        """
        处理错题重练信号
        
        Args:
            question: 要重练的题目
        """
        # 将指定题目设置到当前题目
        self.__setSpecificProblem(question)
        # 清空输入框
        self.__submitLineEdit.clear()
        # 聚焦到输入框
        self.__submitLineEdit.setFocus()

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
