source = [0, 42, 7, 0, 19]
listt = []
for number in source:
    if number != 0:
        listt.append(number)
zeros_count = source.count(0)
listt = listt + [0] * zeros_count
print(listt)