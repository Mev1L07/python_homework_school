# 用 range(60, -1, -1) 倒序计数，time.sleep(1) 让每行间隔一秒打印
import time
for i in range(60,-1,-1):
    print(i)
    time.sleep(1)
