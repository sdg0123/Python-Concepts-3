A = frozenset([1, 2, 3, 4])
B = frozenset([3, 4, 5, 6])

print("A =", A)
print("B =", B)

print("A - B :", A - B)

print("A & B :", A & B)

print("isdisjoint(A, B) :", A.isdisjoint(B))

print("A <= B :", A <= B)

print("A >= B :", A >= B)

print("A ^ B :", A ^ B)

print("A | B :", A | B)
