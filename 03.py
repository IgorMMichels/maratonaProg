anoAtual = int(input())
if anoAtual % 76 == 0:
    print(anoAtual)
else :
    print(anoAtual - ((anoAtual-10)%76) + 76)