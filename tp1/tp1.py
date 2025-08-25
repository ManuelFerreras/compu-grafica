from PIL import Image

def bresenham_line(x0, y0, x1, y1):
    points = []
    deltaX = abs(x1 - x0)
    deltaY = abs(y1 - y0)
    stepX = 1 if x0 < x1 else -1
    stepY = 1 if y0 < y1 else -1
    err = deltaX - deltaY

    while x0 != x1 or y0 != y1:
        points.append((x0, y0))
        e2 = 2 * err
        if e2 > -deltaY:
            err -= deltaY
            x0 += stepX
        if e2 < deltaX:
            err += deltaX
            y0 += stepY
    points.append((x1, y1))  # último píxel
    return points

def new_canvas(width, height, backgroundColor=(255, 255, 255)):
    return [[backgroundColor for _ in range(width)] for _ in range(height)]

def set_pixel(canvas, x, y, color=(0, 0, 0)):
    h = len(canvas)
    w = len(canvas[0])
    if 0 <= x < w and 0 <= y < h:
        canvas[y][x] = color

def save_ppm_p6(filename, canvas):
    h = len(canvas)
    w = len(canvas[0])
    with open(filename, "wb") as f:
        f.write(f"P6\n{w} {h}\n255\n".encode("ascii"))
        for row in canvas:
            for (r, g, b) in row:
                f.write(bytes([r, g, b]))

# --- Programa principal ---
canvas = new_canvas(64, 64, backgroundColor=(255, 255, 255))

# Solo dos líneas diagonales (una X)
lines = [
    (0, 0, 63, 63, (255, 0, 0)),   # diagonal principal roja
    (0, 63, 63, 0, (0, 0, 255)),   # diagonal secundaria azul
]

for x0, y0, x1, y1, color in lines:
    for x, y in bresenham_line(x0, y0, x1, y1):
        set_pixel(canvas, x, y, color)

save_ppm_p6("miLineaSimple.ppm", canvas)
im = Image.open("miLineaSimple.ppm").convert("RGB")
im.save("miLineaSimple.jpg", "JPEG")
