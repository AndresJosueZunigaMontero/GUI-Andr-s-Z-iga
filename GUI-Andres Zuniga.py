import os
import tkinter as tk
import pygame
from PIL import Image, ImageTk

# Inicializar pygame
pygame.mixer.init()

# Funcion para cerrar ventana principal
def close_Ventana():
    print("Cerrar ventana")
    Ventanaprincipal.destroy()

# Configuracion de ventana principal
Ventanaprincipal = tk.Tk()
Ventanaprincipal.title("TAREA DE GUI")
Ventanaprincipal.geometry("500x500")
Ventanaprincipal.resizable(width=False, height=False)

Ventanaprincipal.sec = None

canva1 = tk.Canvas(Ventanaprincipal, bg="red", width=500, height=500)
canva1.pack()

# Solucion de Analisis de numeros
def pares(num):
    if isinstance(num, int) and num > 0:
        return pares_aux(num, 1)
    else:
        return 'Digite un símbolo válido'

def pares_aux(num, op):
    if op > abs(num):
        return ""
    if num % op == 0 and op <= num // op:
        return f"({op}, {num//op}) " + pares_aux(num, op + 1)
    return pares_aux(num, op + 1)

# Ventana de Analisis de numeros
def ananum():                          
    if Ventanaprincipal.sec is not None:
        Ventanaprincipal.sec.destroy()
        #hola
    
    print("Abrir ventana de analisis de numeros")
    ventanaananum = tk.Toplevel()
    Ventanaprincipal.sec = ventanaananum
    ventanaananum.title('Análisis de números')
    ventanaananum.geometry('500x500')
    ventanaananum.resizable(height=False, width=False)

    canvaventanaananum = tk.Canvas(ventanaananum, bg="red")
    canvaventanaananum.config(width=500, height=500)
    canvaventanaananum.create_text(250, 60, text='Análisis de números', font=('Times New Roman', 28, 'bold'))
    canvaventanaananum.create_text(250, 110, text='Esta función le permitirá hallar los múltiplos de un número entero dado en pares, tal que (a * b) = n', font=('Times New Roman', 12), width=400, justify='center')
    canvaventanaananum.create_text(250, 200, text='Digite un número entero: ', font=('Times New Roman', 10), width=400, justify='left')
    textresult = canvaventanaananum.create_text(250, 350, text='', font=('Times New Roman', 18), width=400, justify='center')
    canvaventanaananum.pack()

    entry_num = tk.Entry(canvaventanaananum)
    canvaventanaananum.create_window(250, 255, window=entry_num)

    boton_analizar = tk.Button(canvaventanaananum, text="Analizar", command=lambda: canvaventanaananum.itemconfig(textresult, text=pares(int(entry_num.get())) if entry_num.get().isdigit() else 'Digite un símbolo válido'))
    canvaventanaananum.create_window(250, 450, window=boton_analizar)

    boton_volver2 = tk.Button(canvaventanaananum, text="Volver", command=ventanaananum.destroy)
    canvaventanaananum.create_window(250, 480, window=boton_volver2)

# Ventana ficha personal
def fichap():
    if Ventanaprincipal.sec is not None:
        Ventanaprincipal.sec.destroy()

    ventanafichap = tk.Toplevel()
    Ventanaprincipal.sec = ventanafichap

    ventanafichap.title("FICHA PERSONAL")
    ventanafichap.geometry("800x740")
    ventanafichap.resizable(width=False, height=False)

    canvaventanafichap = tk.Canvas(ventanafichap, bg="red")
    canvaventanafichap.config(width=800, height=900)

    canvaventanafichap.create_text(400, 50,text="MI FICHA PERSONAL",font=("Times New Roman", 24),fill="white")

    # Foto mia
    ruta_foto = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotomia.png")
    img_yo = Image.open(ruta_foto)
    img_yo = img_yo.resize((100, 100))
    foto_yo = ImageTk.PhotoImage(img_yo)
    canvaventanafichap.create_image(400, 120, image=foto_yo)
    canvaventanafichap.foto_yo = foto_yo

    # Datos
    canvaventanafichap.create_text(400, 180, text="Nombre: Andres Zuniga Montero", font=("Times New Roman", 12), fill="white")
    canvaventanafichap.create_text(400, 198, text="Carné: 2026101323", font=("Times New Roman", 12), fill="white")
    canvaventanafichap.create_text(400, 216, text="Edad: 18 años", font=("Times New Roman", 12), fill="white")

    # Biografia
    canvaventanafichap.create_text(400, 240, text="Biografia", font=("Times New Roman", 13, "bold"), fill="white")
    canvaventanafichap.create_text(400, 270, text="Soy un estudiante del tecnológico que le gusta hacer deporte, ejercicio y escuchar música.", font=("Times New Roman", 11), fill="white", width=440, justify="center")
    canvaventanafichap.create_text(400, 307, text="Me gusta el futbol y soy del FCBarcelona", font=("Times New Roman", 11), fill="white", width=440, justify="center")

    # Imagen del mapa
    canvaventanafichap.create_text(400, 345, text="Lugar donde vivo - Cartago", font=("Times New Roman", 12, "bold"), fill="white")
    ruta_mapa = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mapa.png")
    img_mapa = Image.open(ruta_mapa)
    img_mapa = img_mapa.resize((400, 150))
    foto_mapa = ImageTk.PhotoImage(img_mapa)
    canvaventanafichap.create_image(400, 434, image=foto_mapa)
    canvaventanafichap.foto_mapa = foto_mapa

    # Artista favorito
    canvaventanafichap.create_text(400, 532, text="Artista favorito: Eladio Carrion", font=("Times New Roman", 12, "bold"), fill="white")
    canvaventanafichap.create_text(400, 548, text="Genero: Trap Latino / Reggaeton", font=("Times New Roman", 11), fill="white")

    ruta_artista = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ela.png")
    img_artista = Image.open(ruta_artista)
    img_artista = img_artista.resize((100, 100))
    foto_artista = ImageTk.PhotoImage(img_artista)
    canvaventanafichap.create_image(400, 617, image=foto_artista)
    canvaventanafichap.foto_artista = foto_artista

    # Boton para la cancion
    reproduciendo = [False]

    def play_stop():
        if reproduciendo[0] == False:
            try:
                ruta_cancion = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Jovenes Millonarios.mp3")
                pygame.mixer.music.load(ruta_cancion)
                pygame.mixer.music.play()
                reproduciendo[0] = True
                btn_cancion.config(text="Detener cancion")
                ventanafichap.after(10000, parar)
            except Exception as e:
                print("Error al reproducir:", e)
        else:
            parar()

    def parar():
        pygame.mixer.music.stop()
        reproduciendo[0] = False
        btn_cancion.config(text="Reproducir cancion")

    btn_cancion = tk.Button(canvaventanafichap, text="Reproducir cancion", command=play_stop)
    canvaventanafichap.create_window(400, 690, window=btn_cancion)

    boton_volver2 = tk.Button(canvaventanafichap, text="Volver", command=ventanafichap.destroy)
    canvaventanafichap.create_window(400, 720, window=boton_volver2)

    canvaventanafichap.pack()

# Ventana de animacion
def anima():
    if Ventanaprincipal.sec is not None:
        Ventanaprincipal.sec.destroy()

    ventanaanima = tk.Toplevel()
    Ventanaprincipal.sec = ventanaanima

    ventanaanima.title("ANIMACION")
    ventanaanima.geometry("500x500")
    ventanaanima.resizable(width=False, height=False)

    canvaventanaanima = tk.Canvas(ventanaanima, bg="red")
    canvaventanaanima.config(width=500, height=450)
    canvaventanaanima.create_text(250, 30, text="ANIMACION", font=("Times New Roman", 24), fill="white")
    canvaventanaanima.pack()

    # Dimensiones
    ancho = 500
    alto = 450
    radio = 30

    # Estado de la animacion
    corriendo = [True]

    # Esferas
    esfera1 = {"x": 100, "y": 100, "dx": 3, "dy": 2}
    esfera2 = {"x": 300, "y": 300, "dx": -2, "dy": 3}

    # Dibujar esferas en el canvas
    circulo1 = canvaventanaanima.create_oval(
        esfera1["x"]-radio, esfera1["y"]-radio,
        esfera1["x"]+radio, esfera1["y"]+radio,
        fill="blue"
    )
    circulo2 = canvaventanaanima.create_oval(
        esfera2["x"]-radio, esfera2["y"]-radio,
        esfera2["x"]+radio, esfera2["y"]+radio,
        fill="yellow"
    )

    # Control velocidad
    frameabajo = tk.Frame(ventanaanima, bg="red")
    frameabajo.pack(fill="x")

    tk.Label(frameabajo, text="Velocidad:", font=("Times New Roman", 11), bg="red", fg="white").pack(side="left", padx=8)
    velocidad = tk.IntVar(value=3)
    tk.Scale(frameabajo, from_=1, to=10, orient="horizontal", variable=velocidad, bg="red", fg="white", highlightthickness=0).pack(side="left")

    boton_volver3 = tk.Button(frameabajo, text="Volver", command=ventanaanima.destroy)
    boton_volver3.pack(side="right", padx=10, pady=4)

    # Animacion
    def mover():
        if corriendo[0] == False:
            return

        sp = velocidad.get()

        esfera1["x"] += esfera1["dx"] * sp
        esfera1["y"] += esfera1["dy"] * sp

        if esfera1["x"] - radio <= 0 or esfera1["x"] + radio >= ancho:
            esfera1["dx"] *= -1
        if esfera1["y"] - radio <= 0 or esfera1["y"] + radio >= alto:
            esfera1["dy"] *= -1

        esfera2["x"] += esfera2["dx"] * sp
        esfera2["y"] += esfera2["dy"] * sp

        if esfera2["x"] - radio <= 0 or esfera2["x"] + radio >= ancho:
            esfera2["dx"] *= -1
        if esfera2["y"] - radio <= 0 or esfera2["y"] + radio >= alto:
            esfera2["dy"] *= -1

        distancia = ((esfera1["x"] - esfera2["x"]) ** 2 + (esfera1["y"] - esfera2["y"]) ** 2) ** 0.5
        if distancia <= radio * 2:
            esfera1["dx"], esfera2["dx"] = esfera2["dx"], esfera1["dx"]
            esfera1["dy"], esfera2["dy"] = esfera2["dy"], esfera1["dy"]

        canvaventanaanima.coords(circulo1, esfera1["x"]-radio, esfera1["y"]-radio, esfera1["x"]+radio, esfera1["y"]+radio)
        canvaventanaanima.coords(circulo2, esfera2["x"]-radio, esfera2["y"]-radio, esfera2["x"]+radio, esfera2["y"]+radio)

        ventanaanima.after(16, mover)

    ventanaanima.protocol("WM_DELETE_WINDOW", lambda: [corriendo.__setitem__(0, False), ventanaanima.destroy()])
    mover()

# Botones
boton1 = tk.Button(canva1, text="Analisis de numeros", command=ananum) 
boton1.place(x=187, y=100)

boton2 = tk.Button(canva1, text="Ficha personal", command=fichap)
boton2.place(x=200, y=250)

boton3 = tk.Button(canva1, text="Animacion", command=anima)
boton3.place(x=210, y=400)

Ventanaprincipal.mainloop()