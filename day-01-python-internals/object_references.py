a = [10, 20, 30]
b = a

print("A:", id(a))
print("B:", id(b))

print("Same object:", a is b)

b.append(40)

print("A after modifying B:", a)
