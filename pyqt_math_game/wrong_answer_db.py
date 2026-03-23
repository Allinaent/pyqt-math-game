import sqlite3
import os
from datetime import datetime


class WrongAnswerDB:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._db_path = os.path.join(os.path.dirname(__file__), 'wrong_answers.db')
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS wrong_answers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                user_answer TEXT NOT NULL,
                correct_answer TEXT NOT NULL,
                op_type TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()

    def add_wrong_answer(self, question: str, user_answer: str, correct_answer: str, op_type: str):
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO wrong_answers (question, user_answer, correct_answer, op_type, timestamp)
            VALUES (?, ?, ?, ?, ?)
        ''', (question, user_answer, correct_answer, op_type, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
        conn.commit()
        conn.close()

    def get_all_wrong_answers(self, order_by_time_desc: bool = True):
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        order = 'DESC' if order_by_time_desc else 'ASC'
        cursor.execute(f'''
            SELECT id, question, user_answer, correct_answer, op_type, timestamp
            FROM wrong_answers
            ORDER BY timestamp {order}
        ''')
        rows = cursor.fetchall()
        conn.close()
        return rows

    def get_wrong_answer_by_id(self, record_id: int):
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, question, user_answer, correct_answer, op_type, timestamp
            FROM wrong_answers WHERE id = ?
        ''', (record_id,))
        row = cursor.fetchone()
        conn.close()
        return row

    def delete_wrong_answer(self, record_id: int):
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM wrong_answers WHERE id = ?', (record_id,))
        conn.commit()
        conn.close()

    def clear_all_wrong_answers(self):
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM wrong_answers')
        conn.commit()
        conn.close()

    def get_count(self):
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM wrong_answers')
        count = cursor.fetchone()[0]
        conn.close()
        return count
