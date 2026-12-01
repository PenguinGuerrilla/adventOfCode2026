#PROBLEMA 1-1: receber uma lista de ids e retornar o produto dos 3 ids **mais** comuns

ids = {} #define um dict

while 1:
    id = int(input("id: ")) #estava lendo como string e dando bo por isso castei pra int
    if id == 000:
        break
    #isso aqui é uma espécie de hashmap, conta quantas vezes o id ocorreu
    if id in ids:
        ids[id] += 1
    else:
        ids[id] = 1

#define os valores máximos pra fazer o sort e suas chaves
first = second = third = 0
firstkey = secondkey = thirdkey = 0

#sort mais burro imaginável. checa os 3 primeiros e define. penei pra entender que tinha que baixar trocar de lugar
#as outras chaves e valores quando encontrava maior encima

for key, value in ids.items(): #isso seria um for(var as key,value) no php
    if value > first:
        third = second
        second = first
        thirdkey = secondkey
        secondkey = firstkey
        first = value
        firstkey = key
    elif value > second:
        third = second
        thirdkey = secondkey
        second = value
        secondkey = key
    elif value > third:
        third = value
        thirdkey = key
res = firstkey*secondkey*thirdkey
print(res)

#PROBLEMA 1-2: receber uma lista de ids e retornar o produto dos 3 ids **menos** comuns
#ideia: vou fazer o mesmo sort burro porém ao contrário (spoiler: é burro, mas funcionou)

first = second = third = 9999999999
firstkey = secondkey = thirdkey = 0
for key, value in ids.items(): 
    if value < first:
        third = second
        second = first
        thirdkey = secondkey
        secondkey = firstkey
        first = value
        firstkey = key
    elif value < second:
        third = second
        thirdkey = secondkey
        second = value
        secondkey = key
    elif value < third:
        third = value
        thirdkey = key
res = firstkey*secondkey*thirdkey
print(res)
