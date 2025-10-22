import tkinter as tk 

ventana = tk.Tk() # Crear la ventana
ventana.geometry("300x350") #Darle un tamaño a la ventana

etiqueta =tk.Label(ventana, text= "ingrese nombre: ") # texto que se va a mostrar en la ventana
etiqueta.pack()

entrada_de_nombre = tk.Entry(ventana) # Cuadro para ingresar el nombre
entrada_de_nombre.pack() #se utiliza para que me muestre en la ventana

def saludar():
    nombre = entrada_de_nombre.get()
    saludo.config(text=f'hola {nombre} saludos')

boton = tk.Button (ventana, text="saludar", command=saludar,bg="red") 
boton.pack()

saludo = tk.Label(ventana)
saludo.pack()

ventana.mainloop()
