# 用只读模式 "r" 打开文件，read() 一次性读出全部内容
import os

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "111.txt")
f1 = open(path, "r", encoding="utf-8")
print(f1.read())
f1.close()