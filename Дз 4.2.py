lyst = [0, 1, 7, 2, 4, 8]
total = 0
for i in range(0, len(lyst), 2):
    print(i, '=', lyst[i])
    total += lyst[i]
last = lyst[len(lyst)-1]
print('total =', total)
print(last)
result = total * last
print(result)