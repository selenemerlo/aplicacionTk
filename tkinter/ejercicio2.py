import tkinter as tk

ventana = tk.Tk()
ventana.title("boca juniors")
ventana.geometry("300x500")
ventana.resizable(False,False)

frame1 = tk.Frame(ventana, bg="blue", width=200, height=300, bd=5, relief="groove" )
frame1.place(x=65,y=90)


etiqueta = tk.Label(frame1, text="Usuario",bg="yellow")
etiqueta.pack(pady=10)
ingreso_usuario = tk.Entry(frame1)
ingreso_usuario.pack(pady=20)

etiqueta = tk.Label(frame1, text="ingrese la contraseña",bg="yellow")
etiqueta.pack(pady=10)
ingreso_contrasenia = tk.Entry(frame1)
ingreso_contrasenia.pack(pady=20)

usuario_correcto = "admin"
contrasenia_correcta = "bocaespasion"


def iniciar():
    usuario = ingreso_usuario.get()
    contrasenia = ingreso_contrasenia.get()

    if usuario == usuario_correcto and contrasenia == contrasenia_correcta :
        mensajeBienvenida.config(text=f'Inicio sesion con exito', fg="blue")
    else:
        mensajeBienvenida.config(text=f'Usuario o contraseña error!!',fg="red" )


boton = tk.Button (frame1, text="ingresar",command=iniciar,fg="yellow")
boton.pack()

mensajeBienvenida = tk.Label(ventana)
mensajeBienvenida.pack(pady=20)

ventana.mainloop()
