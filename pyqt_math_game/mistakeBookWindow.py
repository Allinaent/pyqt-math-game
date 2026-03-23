# -*- coding: utf-8 -*-
"""
错题本窗口模块 - 用于展示和管理错题记录
提供 QTableWidget 展示错题、错题重练、清空错题等功能
"""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QPushButton,
    QMessageBox, QLabel, QAbstractItemView, QHeaderView
)
from PyQt5.QtCore import Qt, pyqtSignal

from pyqt_math_game.mistakeBook import MistakeBook


class MistakeBookWindow(QMainWindow):
    """错题本窗口类"""
    
    # 信号：当用户选择重练某道错题时发射，携带题目内容
    practice_mistake = pyqtSignal(str)
    
    def __init__(self, parent=None):
        """
        初始化错题本窗口
        
        Args:
            parent: 父窗口
        """
        super().__init__(parent)
        self.__mistake_book = MistakeBook()
        self.__initUi()
        self.__loadMistakes()
    
    def __initUi(self):
        """初始化界面"""
        self.setWindowTitle('错题本')
        self.setMinimumSize(700, 500)
        
        # 中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        
        # 标题标签
        title_label = QLabel('我的错题本')
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        main_layout.addWidget(title_label)
        
        # 统计标签
        self.__count_label = QLabel('错题数量: 0')
        self.__count_label.setStyleSheet("margin: 5px;")
        main_layout.addWidget(self.__count_label)
        
        # 错题表格
        self.__table = QTableWidget()
        self.__table.setColumnCount(6)
        self.__table.setHorizontalHeaderLabels([
            'ID', '题目', '你的答案', '正确答案', '运算类型', '时间'
        ])
        
        # 表格设置
        self.__table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.__table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.__table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.__table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.__table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.__table.horizontalHeader().setSectionResizeMode(5, QHeaderView.ResizeToContents)
        
        # 双击事件 - 重练错题
        self.__table.doubleClicked.connect(self.__onDoubleClicked)
        
        main_layout.addWidget(self.__table)
        
        # 按钮布局
        button_layout = QHBoxLayout()
        
        # 重练按钮
        self.__practice_btn = QPushButton('重练选中题目')
        self.__practice_btn.setToolTip('选中一道错题后点击，将该题目作为主窗口的当前题目')
        self.__practice_btn.clicked.connect(self.__practiceSelected)
        button_layout.addWidget(self.__practice_btn)
        
        # 刷新按钮
        refresh_btn = QPushButton('刷新')
        refresh_btn.setToolTip('重新加载错题列表')
        refresh_btn.clicked.connect(self.__loadMistakes)
        button_layout.addWidget(refresh_btn)
        
        # 清空按钮
        clear_btn = QPushButton('清空所有错题')
        clear_btn.setToolTip('删除所有错题记录（不可恢复）')
        clear_btn.setStyleSheet("color: red;")
        clear_btn.clicked.connect(self.__clearAllMistakes)
        button_layout.addWidget(clear_btn)
        
        # 关闭按钮
        close_btn = QPushButton('关闭')
        close_btn.clicked.connect(self.close)
        button_layout.addWidget(close_btn)
        
        main_layout.addLayout(button_layout)
    
    def __loadMistakes(self):
        """加载错题数据到表格"""
        mistakes = self.__mistake_book.get_all_mistakes(order_by="created_at DESC")
        
        # 更新统计
        self.__count_label.setText(f'错题数量: {len(mistakes)}')
        
        # 清空表格
        self.__table.setRowCount(0)
        
        # 填充数据
        for row_idx, mistake in enumerate(mistakes):
            self.__table.insertRow(row_idx)
            
            # ID
            id_item = QTableWidgetItem(str(mistake['id']))
            id_item.setData(Qt.UserRole, mistake['id'])  # 存储ID用于后续操作
            self.__table.setItem(row_idx, 0, id_item)
            
            # 题目
            self.__table.setItem(row_idx, 1, QTableWidgetItem(mistake['question']))
            
            # 用户答案
            self.__table.setItem(row_idx, 2, QTableWidgetItem(mistake['user_answer']))
            
            # 正确答案
            self.__table.setItem(row_idx, 3, QTableWidgetItem(mistake['correct_answer']))
            
            # 运算类型
            self.__table.setItem(row_idx, 4, QTableWidgetItem(mistake['operation_type']))
            
            # 时间
            self.__table.setItem(row_idx, 5, QTableWidgetItem(str(mistake['created_at'])))
        
        # 如果没有数据，显示提示
        if len(mistakes) == 0:
            self.__table.setRowCount(1)
            empty_item = QTableWidgetItem('暂无错题记录')
            empty_item.setTextAlignment(Qt.AlignCenter)
            self.__table.setItem(0, 1, empty_item)
    
    def __getSelectedMistakeId(self) -> int:
        """
        获取当前选中的错题ID
        
        Returns:
            int: 错题ID，如果没有选中则返回 -1
        """
        selected_items = self.__table.selectedItems()
        if not selected_items:
            return -1
        
        # 获取选中行的第一列（ID列）
        row = selected_items[0].row()
        id_item = self.__table.item(row, 0)
        if id_item:
            return id_item.data(Qt.UserRole)
        return -1
    
    def __getSelectedQuestion(self) -> str:
        """
        获取当前选中的题目内容
        
        Returns:
            str: 题目内容，如果没有选中则返回空字符串
        """
        selected_items = self.__table.selectedItems()
        if not selected_items:
            return ""
        
        row = selected_items[0].row()
        question_item = self.__table.item(row, 1)
        if question_item:
            return question_item.text()
        return ""
    
    def __practiceSelected(self):
        """重练选中的错题"""
        question = self.__getSelectedQuestion()
        if not question or question == '暂无错题记录':
            QMessageBox.information(self, '提示', '请先选择一道错题')
            return
        
        # 发射信号，通知主窗口设置该题目
        self.practice_mistake.emit(question)
        
        QMessageBox.information(
            self, '重练', 
            f'已将题目 "{question}" 设置到主窗口，请切换回主窗口进行练习。'
        )
    
    def __onDoubleClicked(self):
        """双击表格行时的处理"""
        self.__practiceSelected()
    
    def __clearAllMistakes(self):
        """清空所有错题"""
        # 确认对话框
        reply = QMessageBox.question(
            self, '确认清空',
            '确定要清空所有错题记录吗？此操作不可恢复！',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            if self.__mistake_book.clear_all_mistakes():
                self.__loadMistakes()
                QMessageBox.information(self, '成功', '已清空所有错题记录')
            else:
                QMessageBox.warning(self, '错误', '清空错题记录失败')
    
    def refresh(self):
        """刷新错题列表（供外部调用）"""
        self.__loadMistakes()
