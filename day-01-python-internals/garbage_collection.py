import gc


class Node:
    def __init__(self):
        self.reference = None


a = Node()
b = Node()

a.reference = b
b.reference = a

del a
del b

print("Garbage collected:", gc.collect())
