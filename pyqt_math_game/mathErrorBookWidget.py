from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget,
                               QTableWidgetItem, QPushButton, QHeaderView, QMessageBox,
                               QAbstractItemView)
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtGui import QFont

from .mathErrorDB import MathErrorDB


class MathErrorBookWidget(QWidget):
    """错题本窗口类
    展示错题记录，支持重练和清空功能
    """

    # 定义信号：选中错题重练，传递题目内容
    redo_problem = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.error_db = MathErrorDB()
        self.__initUi()

    def __initUi(self):
        """初始化界面"""
        self.setWindowTitle('错题本')
        self.setMinimumSize(800, 600)

        # 创建表格
        self.__table = QTableWidget()
        self.__table.setColumnCount(6)
        self.__table.setHorizontalHeaderLabels(['ID', '题目', '你的答案', '正确答案', '运算类型', '时间'])
        self.__table.setEditTriggers(QAbstractItemView.NoEditTriggers)  # 禁止编辑
        self.__table.setSelectionBehavior(QAbstractItemView.SelectRows)  # 整行选中
        self.__table.setSelectionMode(QAbstractItemView.SingleSelection)  # 单选模式

        # 设置表头自适应
        header = self.__table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        # 设置字体
        font = QFont()
        font.setPointSize(12)
        self.__table.setFont(font)

        # 按钮布局
        btn_layout = QHBoxLayout()

        self.__redoBtn = QPushButton('重新练习')
        self.__redoBtn.clicked.connect(self.__redoProblem)
        self.__redoBtn.setFont(font)

        self.__clearBtn = QPushButton('清空错题')
        self.__clearBtn.clicked.connect(self.__clearAllErrors)
        self.__clearBtn.setFont(font)

        self.__refreshBtn = QPushButton('刷新')
        self.__refreshBtn.clicked.connect(self.loadErrors)
        self.__refreshBtn.setFont(font)

        btn_layout.addWidget(self.__redoBtn)
        btn_layout.addWidget(self.__clearBtn)
        btn_layout.addWidget(self.__refreshBtn)

        # 主布局
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.__table)
        main_layout.addLayout(btn_layout)

        self.setLayout(main_layout)

        # 加载数据
        self.loadErrors()

    def loadErrors(self):
        """加载并显示所有错题记录"""
        errors = self.error_db.get_all_errors()

        # 设置行数
        self.__table.setRowCount(len(errors))

        # 填充数据
        for row, error in enumerate(errors):
            self.__table.setItem(row, 0, QTableWidgetItem(str(error['id'])))
            self.__table.setItem(row, 1, QTableWidgetItem(error['problem']))
            self.__table.setItem(row, 2, QTableWidgetItem(error['user_answer']))
            self.__table.setItem(row, 3, QTableWidgetItem(error['correct_answer']))
            self.__table.setItem(row, 4, QTableWidgetItem(error['operator_type']))
            self.__table.setItem(row, 5, QTableWidgetItem(error['timestamp']))

        # 更新窗口标题显示数量
        self.setWindowTitle(f'错题本 ({len(errors)} 道错题)')

    def __redoProblem(self):
        """重新练习选中的错题"""
        selected_rows = self.__table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, '提示', '请先选择一道错题！')
            return

        # 获取选中行的题目内容（第1列是题目）
        problem_item = self.__table.item(selected_rows[0].row(), 1)
        if problem_item:
            problem = problem_item.text()
            # 发射信号
            self.redo_problem.emit(problem)
            # 关闭窗口
            self.close()

    def __clearAllErrors(self):
        """清空所有错题记录"""
        reply = QMessageBox.question(self, '确认',
                                     '确定要清空所有错题记录吗？此操作不可恢复！',
                                     QMessageBox.Yes | QMessageBox.No,
                                     QMessageBox.No)

        if reply == QMessageBox.Yes:
            self.error_db.clear_all_errors()
            self.loadErrors()
            QMessageBox.information(self, '提示', '错题已清空！')
