# hypot() 用于计算平面两点距离，避免手动展开平方和开根号。
import math

try:
    point_a = (
        float(input("请输入 A 点 x 坐标：")),
        float(input("请输入 A 点 y 坐标：")),
    )
    point_b = (
        float(input("请输入 B 点 x 坐标：")),
        float(input("请输入 B 点 y 坐标：")),
    )
    point_c = (
        float(input("请输入 C 点 x 坐标：")),
        float(input("请输入 C 点 y 坐标：")),
    )
except ValueError:
    print("坐标必须是有效数字。")
except EOFError:
    print("\n输入已结束。")
else:
    # 统一通过点元组计算边长，减少坐标变量顺序出错的机会。
    side_ab = math.dist(point_a, point_b)
    side_bc = math.dist(point_b, point_c)
    side_ac = math.dist(point_a, point_c)
    side_lengths = sorted((side_ab, side_bc, side_ac))

    if side_lengths[0] == 0 or side_lengths[0] + side_lengths[1] <= side_lengths[2]:
        print("这三个点不能构成三角形。")
    else:
        print(f"AB 边的长度：{side_ab:.2f}")
        print(f"BC 边的长度：{side_bc:.2f}")
        print(f"AC 边的长度：{side_ac:.2f}")
