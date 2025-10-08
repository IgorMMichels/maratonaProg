alfabeto = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

deslocaDireita = int(input())
caracteresPalavra = int(input())
palavra = input()
palavraCrypt = ""

cript = [];
for i in range (len(alfabeto)):
    cript.append(alfabeto[(i+deslocaDireita)% 26])

for i in range(caracteresPalavra):
   indice = alfabeto.index(palavra[i])
   palavraCrypt = palavraCrypt + cript[indice]
   
   
print(palavraCrypt)