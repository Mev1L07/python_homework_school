# 先排除无效范围，再判断资格；条件按互斥顺序排列，避免分支被遮蔽。
try:
    age = float(input("Enter your age: "))
except ValueError:
    print("Please enter a valid number.")
except EOFError:
    print("\nInput ended.")
else:
    if age < 0:
        print("Age cannot be negative.")
    elif age > 1000:
        print("Age cannot be greater than 1000.")
    elif age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not eligible to vote.")

