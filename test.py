a = [10, 20, 30, 40, 50, 60]
b = [5, 10, 15, 20, 25, 30]

sub = lambda x, y : x - y
increment = lambda x : x + 1

# c = map(sub, a, b)
c = map(increment, a)
print(list(c))