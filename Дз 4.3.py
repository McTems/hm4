import random
count = random.randint(3, 10)
print("count =", count)
i = 0
lyst=[]
while i < count:
    print(i)
    i += 1
    lyst.append(random.randint(0, 10000))
print(lyst)
lyst2 = []
lyst2.append(lyst[0])
lyst2.append(lyst[2])
lyst2.append(lyst[count -2])
print(lyst2)
