import tkinter as tk

#Ventana Inicial
ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("400x500")
ventana.minsize(400, 500)
ventana.maxsize(600, 700)
ventana.configure(bg="#6A60FC")

#Icono
ruta_icono = "C:\\Users\\Alberto\\Desktop\\Calculadora\\icon.ico" 
ventana.iconbitmap(ruta_icono) 

# variable para almacenar la expresion matematica
expresion = ""

# variable para almacenar el estado del visor
resultado_mostrado = False

# limpiar el visor
def limpiar_visor():
    global expresion
    global resultado_mostrado
    expresion = ""
    visor_texto.set("")
    resultado_mostrado = False

# funcion para actualizar la expresion en el visor
def pulsar_tecla(tecla):
    global expresion
    global resultado_mostrado
    resetear_visor(tecla)
    resultado_mostrado = False
    expresion += str(tecla)
    visor_texto.set(expresion)
    
# funcion para evaluar la expresion matematica
def calcular_resultado():
    global expresion
    global resultado_mostrado
    try:
        resultado = eval(expresion)
        visor_texto.set(str(resultado))
        expresion = str(resultado)
        resultado_mostrado = True
    except:
        visor_texto.set("Error")
        expresion = ""
        resultado_mostrado = False
        
#resetear el visor si se pulsa una tecla despues de mostrar el resultado
def resetear_visor(x):
    global resultado_mostrado
    if resultado_mostrado == True and x in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '.']:
        limpiar_visor()
        resultado_mostrado = False

# Configurar el tamaño dinámico de las columnas y filas
for i in range(5):
    ventana.rowconfigure(i, weight=1)
for i in range(4):
    ventana.columnconfigure(i, weight=1)
    
#Cuadro de texto para mostrar las expresiones y resultado
visor_texto  = tk.StringVar()
visor = tk.Entry(ventana, 
                 textvariable=visor_texto,
                 font=('Franklin Gothic Heavy', 20),
                 cursor='arrow',
                 bd=10,
                 insertwidth=4,
                 width=14,
                 borderwidth=4,
                 justify='right',
                 bg="#CF60FC",
                 fg="#000000",
                 relief='sunken')
visor.grid(row=0,
           column=0,
           columnspan=4,
           sticky='nsew',
           padx=4,
           pady=4)

#botones de la calculadora
botones = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3)
]

#Crear y posisionar los botones
for (texto, fila, columna) in botones:
    if texto in ['/', '*', '-', '+']:
        comando = lambda x=texto: pulsar_tecla(x)
        color_fondo = "#FC6092"
    elif texto == 'C':
        comando = limpiar_visor
        color_fondo = "#9D60FC"
    elif texto == '.':
        comando = lambda x=texto: pulsar_tecla(x)
        color_fondo = "#FFFFFF"
        color_texto = "#000000"
    else:
        comando = lambda x=texto: pulsar_tecla(x)
        color_fondo = "#000000"
        color_texto = "#FFFFFF"
    
    #8:10
    
    #if texto == 'C':
    #    comando = lambda: limpiar_visor()
    #else:
    #    comando = lambda x=texto: pulsar_tecla(x)
    tk.Button(ventana,
                      text=texto,
                      padx=10,
                      pady=10,
                      cursor='hand2',
                      font=('Franklin Gothic Heavy', 20, 'bold'),
                      bd=4,
                      relief='raised',
                      bg=color_fondo,
                      fg=color_texto,
                      activebackground="#6A60FC",
                      command=comando
                      ).grid(row=fila,
                             column=columna,
                             sticky='nsew',
                             padx=4,
                             pady=4)
                
# botón de igual
tk.Button(ventana,
                  text="=",
                  padx=10,
                  pady=10,
                  cursor='hand2',
                  font=('Franklin Gothic Heavy', 20),
                  bg="#FC60F0",
                  fg="#000000",
                  command=calcular_resultado
                  ).grid(row=5,
                         column=0,
                         columnspan=4,
                         sticky='nsew',
                         padx=4,
                         pady=4)
  


    

#Ejecutar la aplicación
ventana.mainloop()
