def contar_pares (lista):
    contador= 0
    for i in lista:
        if i %2== 0:
            contador +=1
    return contador

print(contar_pares([1,2,3,4,5,6,7,8,9]))
