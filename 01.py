[x, y] = map(int, input().split())

operacao = input()

if (operacao == "+"):
    conta = (x + y)
elif (operacao == "-"): 
    conta = (x - y)

print(conta)