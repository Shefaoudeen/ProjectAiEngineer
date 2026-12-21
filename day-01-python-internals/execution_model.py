import dis


def calculate_total(price, quantity):
    total = price * quantity
    return total


dis.dis(calculate_total)

print(calculate_total(100, 5))
