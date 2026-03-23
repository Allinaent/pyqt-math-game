from PyQt5.QtWidgets import (
    QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget, QPushButton, QHBoxLayout, QMessageBox, QHeaderView
)
from PyQt5.QtCore import Qt, pyqtSignal

from .wrong_answer_db import WrongAnswerDB


class WrongAnswerWindow(QMainWindow):
    practice_signal = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._db = WrongAnswerDB()
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle('错题本')
        self.setMinimumSize(800, 500)

        self._table = QTableWidget()
        self._table.setColumnCount(6)
        self._table.setHorizontalHeaderLabels(['ID', '题目', '你的答案', '正确答案', '运算类型', '时间'])
        self._table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self._table.setSelectionBehavior(QTableWidget.SelectRows)
        self._table.setSelectionMode(QTableWidget.SingleSelection)
        self._table.setEditTriggers(QTableWidget.NoEditTriggers)
        self._table.hideColumn(0)

        self._refresh_btn = QPushButton('刷新')
        self._refresh_btn.clicked.connect(self._refresh_table)

        self._practice_btn = QPushButton('重练此题')
        self._practice_btn.clicked.connect(self._practice_selected)

        self._delete_btn = QPushButton('删除此题')
        self._delete_btn.clicked.connect(self._delete_selected)

        self._clear_btn = QPushButton('清空错题本')
        self._clear_btn.clicked.connect(self._clear_all)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self._refresh_btn)
        btn_layout.addWidget(self._practice_btn)
        btn_layout.addWidget(self._delete_btn)
        btn_layout.addWidget(self._clear_btn)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self._table)
        main_layout.addLayout(btn_layout)

        main_widget = QWidget()
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

        self._refresh_table()

    def _refresh_table(self):
        rows = self._db.get_all_wrong_answers(order_by_time_desc=True)
        self._table.setRowCount(len(rows))
        for row_idx, row_data in enumerate(rows):
            for col_idx, value in enumerate(row_data):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)
                self._table.setItem(row_idx, col_idx, item)

    def _practice_selected(self):
        selected_rows = self._table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, '提示', '请先选择一道错题！')
            return

        row = selected_rows[0].row()
        question_item = self._table.item(row, 1)
        if question_item:
            question = question_item.text()
            self.practice_signal.emit(question)
            self.close()

    def _delete_selected(self):
        selected_rows = self._table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, '提示', '请先选择一道错题！')
            return

        reply = QMessageBox.question(
            self, '确认删除', '确定要删除这道错题吗？',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            row = selected_rows[0].row()
            id_item = self._table.item(row, 0)
            if id_item:
                record_id = int(id_item.text())
                self._db.delete_wrong_answer(record_id)
                self._refresh_table()

    def _clear_all(self):
        count = self._db.get_count()
        if count == 0:
            QMessageBox.information(self, '提示', '错题本是空的！')
            return

        reply = QMessageBox.question(
            self, '确认清空', f'确定要清空所有 {count} 道错题吗？',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self._db.clear_all_wrong_answers()
            self._refresh_table()

    def showEvent(self, event):
        self._refresh_table()
        super().showEvent(event)
