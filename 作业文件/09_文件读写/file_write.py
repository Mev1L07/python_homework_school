# 用追加模式 "a" 打开文件，在末尾写入内容；文件不存在时会自动创建
import os

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "111.txt")
f1 = open(path, "a", encoding="utf-8")
f1.write("\nawa")
f1.close()