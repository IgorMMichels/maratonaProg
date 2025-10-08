[V, A, C] = map(int, input().split())

N = int(input())

conta = 0

termina = False

for i in range(N):
    [X, Y] = map(str, input().split())
    if (X == "E"):
        conta += int(Y) * A
        if (int(Y) * A > C):
            print("vazamento")
            termina = True
            break
    elif (X == "S"):
        conta -= int(Y) * V
        
    if (conta < 0):
        conta = 0
    
if termina == False:
    if (conta > C):
        print("vazamento")
    else:
        print(conta)