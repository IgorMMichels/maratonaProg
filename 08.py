[N, L] = map(int, input().split())

nenhum = True
passouId = []
passouQuant = []
for i in range(N):
    [B, A] = map(int, input().split())
    if (A>L):
        passouId.append(B)
        passouQuant.append(A)
        nenhum = False
    
for i in range(len(passouId)):
    print(f"{passouId[i]} {passouQuant[i]}")
    
if (nenhum):
    print("nenhum")
    