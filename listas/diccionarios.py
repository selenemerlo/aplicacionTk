# #diccionarios

# persona = {"nombre": "selene","edad" : 15 , "DNI" : 50663278}
# print(persona["DNI"])


prendas = [{"nombre":"remera", "precio":2500,"tamaños":("s","l","x","xl")},
{"nombre":"zapatillas","precio":5500,"tamaños":(32,40,42)}]

#mostrar los tamaños de la zapatilla
print(prendas[1]["tamaños"])

#mostra el 2do tamaño de las zapatillas
print(prendas[1]["tamaños"][1])



#mostrar por consola el precio de las remeras
print(prendas[0]["precio"])
#mosrar por consola el tamaño "l" de la remera
print(prendas[0]["tamaños"][1])
#mostrar por consola el precio de las zapatillas
print(prendas[1]["precio"])