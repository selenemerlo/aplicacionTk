def es_contrasenia_segura(contrasenia):
    especiales = "·$%&*@"
    numero = False
    mayuscula = False
    minuscula = False
    especial = False
    if len(contrasenia) <8:
        return False 
    for i in contrasenia :
        if i.isdigit():
            numero=True
        elif i.islower():
            minuscula=True
        elif i.isupper():
            mayuscula= True
        elif i in especiales :
            especial =True

    return numero and minuscula and mayuscula and especial

print(es_contrasenia_segura("Boc@jr12"))
print(es_contrasenia_segura("riberfrio"))


