# 从 1 开始累乘，0 阶乘自然得到 1；负数在循环前拒绝。
try:
    number = int(input("请输入一个非负整数："))
except ValueError:
    print("请输入整数。")
except EOFError:
    print("\n输入已结束。")
else:
    if number < 0:
        print("输入错误：阶乘不能用于负数。")
    else:
        result = 1
        for factor in range(1, number + 1):
            result *= factor
        print(f"{number}! = {result}")
