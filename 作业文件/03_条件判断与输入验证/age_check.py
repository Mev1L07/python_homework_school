# elif 避免不必要的嵌套；先验证输入类型和业务范围。
try:
    age = int(input("请输入你的年龄："))
except ValueError:
    print("年龄必须是整数。")
except EOFError:
    print("\n输入已结束。")
else:
    if age < 0:
        print("年龄不能是负数。")
    elif age >= 18:
        print("你已经成年了。")
    else:
        print(f"距离 18 岁还有 {18 - age} 年。")
