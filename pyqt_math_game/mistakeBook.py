# -*- coding: utf-8 -*-
"""
错题本模块 - 用于记录和管理数学游戏中的错题
使用 SQLite 数据库存储错题记录
"""
import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional


class MistakeBook:
    """错题本类，管理错题的数据库操作"""
    
    def __init__(self, db_path: str = None):
        """
        初始化错题本
        
        Args:
            db_path: 数据库文件路径，默认为项目目录下的 data/mistakes.db
        """
        if db_path is None:
            # 默认存储在项目目录下的 data 文件夹中
            current_dir = os.path.dirname(os.path.abspath(__file__))
            project_dir = os.path.dirname(current_dir)
            db_dir = os.path.join(project_dir, "data")
            if not os.path.exists(db_dir):
                os.makedirs(db_dir)
            self.db_path = os.path.join(db_dir, "mistakes.db")
        else:
            self.db_path = db_path
        
        self._init_db()
    
    def _init_db(self):
        """初始化数据库表结构"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建错题表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mistakes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                user_answer TEXT NOT NULL,
                correct_answer TEXT NOT NULL,
                operation_type TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_mistake(self, question: str, user_answer: str, 
                    correct_answer: str, operation_type: str) -> bool:
        """
        添加一条错题记录
        
        Args:
            question: 题目内容
            user_answer: 用户答案
            correct_answer: 正确答案
            operation_type: 运算类型（如：加减乘除）
        
        Returns:
            bool: 是否添加成功
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO mistakes (question, user_answer, correct_answer, operation_type, created_at)
                VALUES (?, ?, ?, ?, ?)
            ''', (question, user_answer, correct_answer, operation_type, datetime.now()))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"添加错题失败: {e}")
            return False
    
    def get_all_mistakes(self, order_by: str = "created_at DESC") -> List[Dict]:
        """
        获取所有错题记录
        
        Args:
            order_by: 排序方式，默认按时间倒序
        
        Returns:
            List[Dict]: 错题记录列表
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 安全地处理排序参数
            valid_orders = {
                "created_at DESC": "created_at DESC",
                "created_at ASC": "created_at ASC",
                "id DESC": "id DESC",
                "id ASC": "id ASC"
            }
            order_clause = valid_orders.get(order_by, "created_at DESC")
            
            cursor.execute(f'''
                SELECT id, question, user_answer, correct_answer, operation_type, created_at
                FROM mistakes
                ORDER BY {order_clause}
            ''')
            
            rows = cursor.fetchall()
            conn.close()
            
            # 转换为字典列表
            mistakes = []
            for row in rows:
                mistakes.append({
                    "id": row[0],
                    "question": row[1],
                    "user_answer": row[2],
                    "correct_answer": row[3],
                    "operation_type": row[4],
                    "created_at": row[5]
                })
            
            return mistakes
        except Exception as e:
            print(f"获取错题失败: {e}")
            return []
    
    def get_mistake_by_id(self, mistake_id: int) -> Optional[Dict]:
        """
        根据ID获取单条错题记录
        
        Args:
            mistake_id: 错题ID
        
        Returns:
            Optional[Dict]: 错题记录字典，如果不存在则返回 None
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, question, user_answer, correct_answer, operation_type, created_at
                FROM mistakes
                WHERE id = ?
            ''', (mistake_id,))
            
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {
                    "id": row[0],
                    "question": row[1],
                    "user_answer": row[2],
                    "correct_answer": row[3],
                    "operation_type": row[4],
                    "created_at": row[5]
                }
            return None
        except Exception as e:
            print(f"获取错题失败: {e}")
            return None
    
    def clear_all_mistakes(self) -> bool:
        """
        清空所有错题记录
        
        Returns:
            bool: 是否清空成功
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("DELETE FROM mistakes")
            # 重置自增ID
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='mistakes'")
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"清空错题失败: {e}")
            return False
    
    def get_mistake_count(self) -> int:
        """
        获取错题总数
        
        Returns:
            int: 错题数量
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("SELECT COUNT(*) FROM mistakes")
            count = cursor.fetchone()[0]
            
            conn.close()
            return count
        except Exception as e:
            print(f"获取错题数量失败: {e}")
            return 0
    
    def delete_mistake(self, mistake_id: int) -> bool:
        """
        删除单条错题记录
        
        Args:
            mistake_id: 错题ID
        
        Returns:
            bool: 是否删除成功
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("DELETE FROM mistakes WHERE id = ?", (mistake_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"删除错题失败: {e}")
            return False
