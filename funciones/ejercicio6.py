def iniciar_sesion(usuarioI,contraseniaI):
    usuario = "admin"
    contrasenia = "12345"
    intentos = 0
    while intentos <3 :
        if usuarioI== usuario and contraseniaI== contrasenia:
            print("ingresaste al sistema")
            return True
        else :
            print("ingresaste mal el usuario y contraseña")
            intentos +=1
        if intentos <3:
            usuarioI = input("ingresa el usuario: ")
            contrasenia = input("ingrese la contraseñia: ")
    print ("acceso denegado")
    return False
print(iniciar_sesion("admimmm","12345"))