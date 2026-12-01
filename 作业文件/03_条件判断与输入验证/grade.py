# 有效范围检查放在等级判断之前，避免无效成绩被误分类。
try:
    score = float(input("请输入你的 Python 考试成绩（0 到 100）："))
except ValueError:
    print("成绩必须是有效数字。")
except EOFError:
    print("\n输入已结束。")
else:
    if not 0 <= score <= 100:
        print("成绩应在 0 到 100 之间。")
    elif score >= 85:
        print("优秀")
    elif score >= 75:
        print("良好")
    elif score >= 60:
        print("及格")
    else:
        print("不及格，继续努力。")
