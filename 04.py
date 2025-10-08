import math
diametro = int(input())

[A, L, P] = map(int, input().split())

if diametro <= A and diametro <= L and diametro <= P: 
    print("S")
else:
    print("N")