import sqlite3
import os
from datetime import datetime


class MathErrorDB:
    """错题数据库管理类
    用于存储和管理数学游戏中的错题记录
    """

    def __init__(self, db_path='math_errors.db'):
        """初始化数据库连接和表"""
        self.db_path = db_path
        self._create_table()

    def _connect(self):
        """建立数据库连接"""
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        """创建错题记录表"""
        conn = self._connect()
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS errors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                problem TEXT NOT NULL,
                user_answer TEXT NOT NULL,
                correct_answer TEXT NOT NULL,
                operator_type TEXT NOT NULL,
                timestamp DATETIME NOT NULL
            )
        ''')

        conn.commit()
        conn.close()

    def insert_error(self, problem, user_answer, correct_answer, operator_type):
        """插入一条错题记录
        
        Args:
            problem: 题目内容
            user_answer: 用户答案
            correct_answer: 正确答案
            operator_type: 运算类型（如+、-、×、÷）
        """
        conn = self._connect()
        cursor = conn.cursor()

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        cursor.execute('''
            INSERT INTO errors (problem, user_answer, correct_answer, operator_type, timestamp)
            VALUES (?, ?, ?, ?, ?)
        ''', (problem, user_answer, correct_answer, operator_type, timestamp))

        conn.commit()
        conn.close()

    def get_all_errors(self, order_by='timestamp DESC'):
        """获取所有错题记录
        
        Args:
            order_by: 排序方式，默认按时间降序（最新的在前）
            
        Returns:
            list: 错题记录列表，每条记录为字典格式
        """
        conn = self._connect()
        cursor = conn.cursor()

        cursor.execute(f'''
            SELECT id, problem, user_answer, correct_answer, operator_type, timestamp
            FROM errors
            ORDER BY {order_by}
        ''')

        rows = cursor.fetchall()
        conn.close()

        # 转换为字典格式
        errors = []
        for row in rows:
            errors.append({
                'id': row[0],
                'problem': row[1],
                'user_answer': row[2],
                'correct_answer': row[3],
                'operator_type': row[4],
                'timestamp': row[5]
            })

        return errors

    def delete_error(self, error_id):
        """删除指定ID的错题记录
        
        Args:
            error_id: 错题记录ID
        """
        conn = self._connect()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM errors WHERE id = ?', (error_id,))

        conn.commit()
        conn.close()

    def clear_all_errors(self):
        """清空所有错题记录"""
        conn = self._connect()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM errors')
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='errors'")  # 重置自增ID

        conn.commit()
        conn.close()

    def get_error_count(self):
        """获取错题总数
        
        Returns:
            int: 错题记录数量
        """
        conn = self._connect()
        cursor = conn.cursor()

        cursor.execute('SELECT COUNT(*) FROM errors')
        count = cursor.fetchone()[0]

        conn.close()
        return count


if __name__ == '__main__':
    # 测试代码
    db = MathErrorDB()

    # 插入测试数据
    db.insert_error('1 + 1 =', '3', '2', '+')
    db.insert_error('10 - 5 =', '4', '5', '-')

    # 获取所有错题
    errors = db.get_all_errors()
    print(f"错题数量: {len(errors)}")
    for err in errors:
        print(err)

    # 清空测试
    # db.clear_all_errors()
    # print(f"清空后错题数量: {db.get_error_count()}")
