# -*- coding: utf-8 -*-
"""
错题本功能测试脚本
"""
import os
import sys

# 设置测试数据库路径
test_db = './data/test_mistakes.db'

# 清理之前的测试数据
if os.path.exists(test_db):
    os.remove(test_db)

from pyqt_math_game.mistakeBook import MistakeBook

print('=== 错题本功能测试 ===')
print()

# 1. 测试初始化
print('1. 测试初始化...')
mb = MistakeBook(db_path=test_db)
print('   ✓ 数据库初始化成功')
print(f'   数据库路径: {mb.db_path}')
print()

# 2. 测试添加错题
print('2. 测试添加错题...')
mb.add_mistake('1+2+3', '5', '6', '加法')
mb.add_mistake('10-3-2', '8', '5', '减法')
mb.add_mistake('4*5', '25', '20', '乘法')
print('   ✓ 添加了3道错题')
print()

# 3. 测试获取错题数量
print('3. 测试获取错题数量...')
count = mb.get_mistake_count()
print(f'   ✓ 错题数量: {count}')
assert count == 3, f'期望3，实际{count}'
print()

# 4. 测试获取所有错题
print('4. 测试获取所有错题...')
mistakes = mb.get_all_mistakes()
print(f'   ✓ 获取到 {len(mistakes)} 条记录')
for m in mistakes:
    print(f'     - [{m["id"]}] {m["question"]}: 你的答案={m["user_answer"]}, 正确答案={m["correct_answer"]}, 类型={m["operation_type"]}')
print()

# 5. 测试按ID获取错题
print('5. 测试按ID获取错题...')
mistake = mb.get_mistake_by_id(1)
print(f'   ✓ ID=1 的错题: {mistake["question"]}')
assert mistake['question'] == '1+2+3'
print()

# 6. 测试删除单条错题
print('6. 测试删除单条错题...')
mb.delete_mistake(1)
count = mb.get_mistake_count()
print(f'   ✓ 删除后错题数量: {count}')
assert count == 2
print()

# 7. 测试清空所有错题
print('7. 测试清空所有错题...')
mb.clear_all_mistakes()
count = mb.get_mistake_count()
print(f'   ✓ 清空后错题数量: {count}')
assert count == 0
print()

# 清理测试数据
if os.path.exists(test_db):
    os.remove(test_db)

print('=== 所有测试通过! ===')
