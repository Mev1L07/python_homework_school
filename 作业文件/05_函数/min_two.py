# 自定义函数把比较逻辑单独封装，便于练习参数、返回值和条件分支。
def min_two(first, second):
    if first < second:
        return first
    return second


try:
    first = float(input("请输入一个数："))
    second = float(input("请输入另一个数："))
except ValueError:
    print("输入的不是有效数字。")
except EOFError:
    print("\n输入已结束。")
else:
    print(f"{first} 和 {second} 中的最小值是 {min_two(first, second)}")