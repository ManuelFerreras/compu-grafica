import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
# Importar las funciones de utils y los algoritmos desarrollados en clase
from utils import new_canvas, set_pixel, save_png
from bresenhamLine import bresenham_line
from middlePointCircle import middle_point_circle

WIDTH, HEIGHT = 400, 400 # Tamaño de canvas/ventana
COLOR = (255, 255, 255) # Color de figuras

# 1) Crear el canvas lógico (array de píxeles) con WIDTH y HEIGHT, inicializado con fondo negro
canvas_data = new_canvas(WIDTH, HEIGHT, (0, 0, 0)) # Pista: usen la función de utils que crea un lienzo vacío

# Tkinter setup
root = tk.Tk()
root.title("Mini Paint Casero")

# Imagen con Pillow para usar en Tkinter 
img = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0)) # Asigno un color de fondo de la ventana de dibujo, modo oscuro
photo = ImageTk.PhotoImage(img)
label = tk.Label(root, image=photo)
label.pack()

# Estado
mode = tk.StringVar(value="linea")
points = [] # Variable global de puntos

# Copia el canvas lógico a la imagen Pillow y la refresca en Tkinter, para poder mantener la lógica de nuestros algoritmos.
def redraw_canvas():
    global photo, img
    # Flatten de los píxeles
    pixels = [pix for row in canvas_data for pix in row]
    img.putdata(pixels)
    photo = ImageTk.PhotoImage(img)
    label.config(image=photo)
    label.image = photo

# Maneja los clicks de los botones según el modo de dibujo (línea, círculo, etc.)
def on_click(event):
    global points # points es una matriz de puntos donde se hace click points[0] es el primer click points[1] es el segundo y así...
    points.append((event.x, event.y)) # Guarda las posiciones x, y que vienen en el event de click.

    # --- Dibujar Línea ---
    if mode.get() == "linea" and len(points) == 2: # Se necesitan 2 puntos.
        # 2) Generar la lista de puntos de la línea entre points[0] y points[1] con el algoritmo visto en clase
        # El primer click es el inicio de la linea y el segundo es el final.
        linea = bresenham_line(points[0][0], points[0][1], points[1][0], points[1][1])
        # 3) Dibujar esos puntos en el canvas usando la función adecuada
        # Pista: hay que recorrer la lista de puntos y pintar píxel por píxel
        for x, y in linea:
            set_pixel(canvas_data, x, y, COLOR)
        redraw_canvas() # Siempre redibujo el canvas luego de agregar una figura.
        points = [] # Vacío points para poder dibujar la siguiente figura.

    # --- Dibujar Rectángulo ---
    elif mode.get() == "rect" and len(points) == 2: # Se necesitan 2 puntos.
        x0, y0 = points[0] # El primer click es un punto arriba a la izquierda.
        x1, y1 = points[1] # El segundo click es un punto abajo a la derecha.
        # 4) Dibujar los cuatro lados usando el algoritmo de línea
        # Pista: arriba, derecha, abajo, izquierda
        # Lado superior (x0,y0) a (x1,y0)
        linea_arriba = bresenham_line(x0, y0, x1, y0)
        for x, y in linea_arriba:
            set_pixel(canvas_data, x, y, COLOR)
        
        # Lado derecho (x1,y0) a (x1,y1)
        linea_derecha = bresenham_line(x1, y0, x1, y1)
        for x, y in linea_derecha:
            set_pixel(canvas_data, x, y, COLOR)
        
        # Lado inferior (x1,y1) a (x0,y1)
        linea_abajo = bresenham_line(x1, y1, x0, y1)
        for x, y in linea_abajo:
            set_pixel(canvas_data, x, y, COLOR)
        
        # Lado izquierdo (x0,y1) a (x0,y0)
        linea_izquierda = bresenham_line(x0, y1, x0, y0)
        for x, y in linea_izquierda:
            set_pixel(canvas_data, x, y, COLOR)
        redraw_canvas() # Siempre redibujo el canvas luego de agregar una figura.
        points = [] # Vacío points para poder dibujar la siguiente figura.

    # --- Dibujar Círculo ---
    elif mode.get() == "circle" and len(points) == 2: # Se necesitan 2 puntos.
        (cx, cy), (px, py) = points # El primer click es el centro del círculo.
        r = int(((px - cx) ** 2 + (py - cy) ** 2) ** 0.5) # Con el segundo click, se calcula el radio.
        # 5) Generar los puntos del círculo con el algoritmo visto en clase
        circulo = middle_point_circle(cx, cy, r)
        # 6) Pintar los píxeles en el canvas
        for x, y in circulo:
            set_pixel(canvas_data, x, y, COLOR)
        redraw_canvas() # Siempre redibujo el canvas luego de agregar una figura.
        points = [] # Vacío points para poder dibujar la siguiente figura.

    # --- Dibujar Triángulo ---
    elif mode.get() == "tri" and len(points) == 3:# 7) ¿Cuántos puntos se necesitan para dibujar un triángulo?
         # 7) Dibujar las n líneas necesarias que conectan los puntos usando el algoritmo correspondiente
         # Línea del punto 0 al punto 1
         linea1 = bresenham_line(points[0][0], points[0][1], points[1][0], points[1][1])
         for x, y in linea1:
             set_pixel(canvas_data, x, y, COLOR)
         
         # Línea del punto 1 al punto 2
         linea2 = bresenham_line(points[1][0], points[1][1], points[2][0], points[2][1])
         for x, y in linea2:
             set_pixel(canvas_data, x, y, COLOR)
         
         # Línea del punto 2 al punto 0 (cierra el triángulo)
         linea3 = bresenham_line(points[2][0], points[2][1], points[0][0], points[0][1])
         for x, y in linea3:
             set_pixel(canvas_data, x, y, COLOR)
         
         # 8) ¿Falta hacer algo?
         redraw_canvas() # Siempre redibujo el canvas luego de agregar una figura.
         points = [] # Vacío points para poder dibujar la siguiente figura.


def save_image():
    # 9) Guardar la imagen como .png usando la función vista en clase
    filename = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("PNG files", "*.png")])
    if filename:
        save_png(filename, canvas_data)


# Creamos los botones con Tkinter en un recuadro distinto al canvas
frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Línea", command=lambda: mode.set("linea")).pack(side=tk.LEFT)
tk.Button(frame, text="Rectángulo", command=lambda: mode.set("rect")).pack(side=tk.LEFT)
tk.Button(frame, text="Círculo", command=lambda: mode.set("circle")).pack(side=tk.LEFT)
tk.Button(frame, text="Triángulo", command=lambda: mode.set("tri")).pack(side=tk.LEFT)
tk.Button(frame, text="Guardar", command=save_image).pack(side=tk.LEFT)

# Me suscribo al evento click izquierdo en el canvas creado con Tkinter
label.bind("<Button-1>", on_click)

# Mostrar fondo con el color de fondo inicial
redraw_canvas()

# Ejecutamos Tkinter para iniciar el bucle de eventos de la ventana.
root.mainloop()
