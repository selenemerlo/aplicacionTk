import tkinter as tk

ventana = tk.Tk()
ventana.title("squad buster")
ventana.geometry("300x500")
ventana.resizable(False,False)


etiqueta = tk.Label(ventana, text="ingrese su usuario o correo electronico")
etiqueta.pack()
ingreso_usuario = tk.Entry(ventana)
ingreso_usuario.pack()

etiqueta = tk.Label(ventana, text="ingrese la contraseña")
etiqueta.pack()
ingreso_contrasenia = tk.Entry(ventana)
ingreso_contrasenia.pack()

usuario_correcto = "admin"
contrasenia_correcta = "bocaespasion"


def iniciar():
    usuario = ingreso_usuario.get()
    contrasenia = ingreso_contrasenia.get()

    if usuario == usuario_correcto and contrasenia == contrasenia_correcta :
        mensajeBienvenida.config(text=f'Inicio sesion con exito', fg="blue")
    else:
        "acceso denegado"
        mensajeBienvenida.config(text=f'Usuario o contraseña error!!',fg="red" )


boton = tk.Button (ventana, text="ingresar",command=iniciar,fg="violet")
boton.pack()

mensajeBienvenida = tk.Label(ventana)
mensajeBienvenida.pack()

ventana.mainloop()
