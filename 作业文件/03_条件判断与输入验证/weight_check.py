# 先校验输入和正数范围，再做除法，避免非法输入和除零问题。
try:
    height = float(input("请输入身高（米）："))
    weight = float(input("请输入体重（公斤）："))
except ValueError:
    print("身高和体重必须是有效数字。")
except EOFError:
    print("\n输入已结束。")
else:
    if height <= 0 or weight <= 0:
        print("身高和体重都必须大于 0。")
    else:
        bmi = weight / height**2

        print(f"你的 BMI 是：{bmi:.1f}")
        if bmi < 18.5:
            print("偏瘦")
        elif bmi < 24:
            print("正常")
        elif bmi < 28:
            print("超重")
        else:
            print("肥胖")
