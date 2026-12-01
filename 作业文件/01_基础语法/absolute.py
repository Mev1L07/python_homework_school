# abs() 已清楚表达绝对值运算，不需要重复手写正负判断。
try:
    number = float(input("请输入一个数："))
except ValueError:
    print("输入的不是有效数字。")
except EOFError:
    print("\n输入已结束。")
else:
    print(f"{number} 的绝对值是：{abs(number)}")
