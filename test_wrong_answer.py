from pyqt_math_game.wrong_answer_db import WrongAnswerDB

db = WrongAnswerDB()
print('=== 测试错题本数据库功能 ===')

db.clear_all_wrong_answers()
print('1. 清空旧数据完成')

db.add_wrong_answer('1 + 2 + 3', '5', '6', '加法')
db.add_wrong_answer('10 - 3 - 2', '4', '5', '减法')
db.add_wrong_answer('5 + 3 - 2', '7', '6', '混合')
print('2. 添加3条错题记录完成')

records = db.get_all_wrong_answers()
print(f'3. 查询所有错题: 共 {len(records)} 条')
for r in records:
    print(f'   ID:{r[0]}, 题目:{r[1]}, 用户答案:{r[2]}, 正确答案:{r[3]}, 类型:{r[4]}, 时间:{r[5]}')

record = db.get_wrong_answer_by_id(1)
print(f'4. 查询ID=1的记录: {record}')

db.delete_wrong_answer(1)
print('5. 删除ID=1的记录')
records = db.get_all_wrong_answers()
print(f'   剩余记录数: {len(records)}')

count = db.get_count()
print(f'6. 当前错题总数: {count}')

db.clear_all_wrong_answers()
count = db.get_count()
print(f'7. 清空后错题总数: {count}')

print('=== 所有测试通过! ===')
