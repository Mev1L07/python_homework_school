# 年份条件只在正整数通过校验后执行，避免无效文本直接导致程序退出。
try:
    year = int(input("请输入年份："))
except ValueError:
    print("年份必须是整数。")
except EOFError:
    print("\n输入已结束。")
else:
    if year <= 0:
        print("年份必须大于 0。")
    elif year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
        print(f"{year} 年是闰年。")
    else:
        print(f"{year} 年是平年。")
