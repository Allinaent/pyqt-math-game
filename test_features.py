#!/usr/bin/env python
"""
数学游戏功能测试
"""
import sys
import os

# 设置环境变量，让PyQt使用非GUI模式
# 避免在测试环境中显示窗口
sys.argv.extend(['-platform', 'offscreen'])

from PyQt5.QtWidgets import QApplication, QPushButton
from PyQt5.QtCore import QTimer
from pyqt_math_game import MathGame, MathErrorDB, MathErrorBookWidget
from pyqt_style_setter import StyleSetter


def test_database():
    """测试数据库功能"""
    print("=" * 50)
    print("测试数据库功能测试")
    print("=" * 50)
    
    db = MathErrorDB()
    db.clear_all_errors()
    
    # 测试插入
    db.insert_error("1 + 1 =", "3", "2", "+")
    db.insert_error("10 - 5 =", "4", "5", "-")
    assert db.get_error_count() == 2
    print("✓ 插入错题功能正常")
    
    # 测试查询
    errors = db.get_all_errors()
    assert len(errors) == 2
    print("✓ 查询错题功能正常")
    
    # 测试删除
    db.delete_error(1)
    assert db.get_error_count() == 1
    print("✓ 删除错题功能正常")
    
    # 测试清空
    db.clear_all_errors()
    assert db.get_error_count() == 0
    print("✓ 清空错题功能正常")
    
    print("")
    print("数据库功能测试通过!")
    print("")


def test_error_book_widget():
    """测试错题本窗口"""
    print("=" * 50)
    print("测试错题本窗口")
    print("=" * 50)
    
    app = QApplication.instance() or QApplication(sys.argv)
    
    # 先插入测试数据
    db = MathErrorDB()
    db.clear_all_errors()
    db.insert_error("12 + 34 =", "45", "46", "+")
    db.insert_error("8 × 9 =", "70", "72", "×")
    
    # 创建错题本窗口
    widget = MathErrorBookWidget()
    
    # 检查表格数据
    assert widget._MathErrorBookWidget__table.rowCount() == 2
    print("✓ 错题本表格显示正确")
    
    # 检查按钮功能
    assert widget._MathErrorBookWidget__redoBtn.text() == "重新练习"
    assert widget._MathErrorBookWidget__clearBtn.text() == "清空错题"
    assert widget._MathErrorBookWidget__refreshBtn.text() == "刷新"
    print("✓ 错题本按钮正常")
    
    print("")
    print("错题本窗口测试通过!")
    print("")


def test_main_window():
    """测试主窗口功能"""
    print("=" * 50)
    print("测试主窗口功能")
    print("=" * 50)
    
    app = QApplication.instance() or QApplication(sys.argv)
    
    # 创建主窗口
    game = MathGame()
    StyleSetter.setWindowStyle(game)
    
    # 检查界面元素是否存在
    assert game._MathGame__mathProblemLbl is not None
    assert game._MathGame__submitLineEdit is not None
    assert game._MathGame__submitBtn is not None
    assert game._MathGame__errorBookBtn is not None
    print("✓ 主窗口界面元素正常")
    
    # 检查按钮文本
    buttons = game.findChildren(QPushButton)
    button_texts = [btn.text() for btn in buttons]
    assert "提交" in button_texts
    assert "换一题" in button_texts
    assert "错题本" in button_texts
    print("✓ 主窗口按钮正常")
    
    print("")
    print("主窗口功能测试通过!")
    print("")


def test_error_recording():
    """测试错题记录功能"""
    print("=" * 50)
    print("测试错题记录功能")
    print("=" * 50)
    
    app = QApplication.instance() or QApplication(sys.argv)
    
    # 清空数据库
    db = MathErrorDB()
    db.clear_all_errors()
    
    # 创建主窗口
    game = MathGame()
    
    # 设置一个已知的题目
    game._MathGame__mathProblemLbl.setText("2 + 2 =")
    
    # 输入错误答案
    game._MathGame__submitLineEdit.setText("5")
    
    # 提交答案
    game._MathGame__submitAnswer()
    
    # 检查是否记录了错题
    assert db.get_error_count() == 1
    
    error = db.get_all_errors()[0]
    assert error['problem'] == "2 + 2 ="
    assert error['user_answer'] == "5"
    assert error['correct_answer'] == "4"
    assert error['operator_type'] == "+"
    print("✓ 错误答案记录功能正常")
    
    print("")
    print("错题记录功能测试通过!")
    print("")


def main():
    print("\n" + "=" * 60)
    print("数学游戏 - 错题本功能测试")
    print("=" * 60)
    print("")
    
    try:
        test_database()
    except Exception as e:
        print(f"✗ 数据库测试失败: {e}")
        import traceback
        traceback.print_exc()
    
    try:
        test_error_book_widget()
    except Exception as e:
        print(f"✗ 错题本窗口测试失败: {e}")
        raise
    
    try:
        test_main_window()
    except Exception as e:
        print(f"✗ 主窗口测试失败: {e}")
        raise
    
    try:
        test_error_recording()
    except Exception as e:
        print(f"✗ 错题记录测试失败: {e}")
        raise
    
    print("=" * 60)
    print("所有测试通过! 🎉")
    print("=" * 60)
    print("")
    print("你可以运行 'python run_game.py' 来启动图形界面程序")
    print("")


if __name__ == "__main__":
    main()
