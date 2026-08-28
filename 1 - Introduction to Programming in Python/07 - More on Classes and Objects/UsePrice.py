from Security.Price import Price


p1 = Price()
p2 = Price(12.34)
print(p1)
print(p2)


p3 = Price(22.34)
p4 = Price(10.67)

print(p3 - p4)
print(p3 + p4)
print(p3 / p4)
print(p3 * p4)
print(p3 // p4)
print(p3 ** p4)
print(p3 < p4)
print(p3 <= p4)
print(p3 == p4)
print(p3 != p4)
print(p3 > p4)
print(p3 >= p4)

