def contar_letra (texto,letra):
    contador = 0
    for i in texto:
        if i == letra:
            contador +=1 
    return contador

print(contar_letra("programacion","o"))