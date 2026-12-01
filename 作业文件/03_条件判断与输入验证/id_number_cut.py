# 切片前检查最短长度，避免把不完整输入误当成有效出生日期。
try:
    id_number = input("请输入身份证号码：").strip()
except EOFError:
    print("\n输入已结束。")
else:
    if len(id_number) < 14 or not id_number[6:14].isdigit():
        print("号码长度不足或出生日期部分不是数字。")
    else:
        print(f"出生日期：{id_number[6:14]}")