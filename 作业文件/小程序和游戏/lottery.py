import random
x=[]
for i in range(1,50):
    x.append(f"学生{i}")
print(x)
print(f"三等奖名单:{random.choice(x)}")  
print(f"二等奖名单:{random.choice(x)}")
print(f"一等奖名单:{random.choice(x)}")