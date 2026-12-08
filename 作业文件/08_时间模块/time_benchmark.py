# 用 time.time() 记录起止时刻，测量空循环（pass）的耗时
import time
t1 = time.time()

for i in range(100000):
    pass

t2 = time.time()
print(t2 - t1)