def dni_valido(dni):
    dni = str(dni)
    if dni.isdigit() and len(dni) >= 7 and len(dni)<= 8:
        return True
    else:
        return False
    
print(dni_valido("4867537"))
print(dni_valido("83845J397"))