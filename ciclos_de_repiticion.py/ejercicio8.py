lista = [13,15,23,15,12,7,9,7]
unicos = []

for i in lista:
    if i not in unicos :
        unicos.append(i)
print("los elementos unicos de la lista son:",unicos)
print("cantidad de elemenos dentro de la lista:",len(unicos))
