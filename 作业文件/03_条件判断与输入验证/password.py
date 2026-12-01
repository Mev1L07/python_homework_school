# 密码按字符串比较，避免把前导零等字符意外转换成数字。
try:
    password = input("请输入密码：")
except EOFError:
    print("\n输入已结束。")
else:
    if password == "123":
        print("密码正确，欢迎你！")
    else:
        print("密码错误。")
