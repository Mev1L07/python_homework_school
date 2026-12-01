# 列表推导式集中完成相同的转换；sum() 表达“求和”的意图。
try:
    numbers = [
        float(input(f"请输入第 {index} 个数："))
        for index in range(1, 4)
    ]
except ValueError:
    print("输入的不是有效数字。")
except EOFError:
    print("\n输入已结束。")
else:
    print(f"三个数的和是：{sum(numbers)}")
