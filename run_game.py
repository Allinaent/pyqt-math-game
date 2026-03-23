#!/usr/bin/env python
"""
数学游戏启动脚本
运行此脚本可以启动带有错题本功能的数学游戏
"""
import sys
from PyQt5.QtWidgets import QApplication
from pyqt_style_setter import StyleSetter
from pyqt_math_game import MathGame


def main():
    app = QApplication(sys.argv)
    game = MathGame()
    StyleSetter.setWindowStyle(game)
    game.resize(600, 400)
    game.show()
    
    # 启动事件循环
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
