import time
import sys
import random
import threading
import os

# Configuración para Windows (colores y tamaño de consola)
if os.name == 'nt':
    import ctypes
    kernel32 = ctypes.windll.kernel32
    kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    os.system('mode con: cols=100 lines=30')

# Intentar importar colorama para compatibilidad en Windows
try:
    import colorama
    colorama.init()
except ImportError:
    pass

lock = threading.Lock()
RESET = "\033[0m"
GREEN = "\033[32m"
COLORS = ["\033[31m", "\033[33m", "\033[34m", "\033[35m", "\033[36m", "\033[91m", "\033[93m"]

tree = [
    "     *     ",
    "     *     ",
    "    ***    ",
    "   *****   ",
    "  *******  ",
    " ********* ",
    "***********",
    "    ||| ",
    "    ||| "
]

lyrics = [
    "A face-on lover",
    "with a fire in his heart",
    "A man undercover",
    "But you tore me apart",
    "oh-ooh",
    "Now I've found a real love",
    "You'll never fool me again"
]

running = True

def clear_screen():
    print("\033[2J", end="")
    print("\033[H", end="")  # Mueve el cursor a casa (mejora la limpieza)

def move(y, x):
    print(f"\033[{y};{x}H", end="")

def draw_tree():
    with lock:
        for i, line in enumerate(tree):
            move(i + 3, 5)
            for char in line:
                if char == '*':
                    print(random.choice(COLORS) + char + RESET, end="")
                elif char == '|':
                    print("\033[33m" + char + RESET, end="")
                else:
                    print(char, end="")
            print()  # Nueva línea después de cada fila
        sys.stdout.flush()

def blink_lights():
    while running:
        draw_tree()
        time.sleep(0.2)

def type_text():
    row_start = 5
    col_start = 30
    for i, line in enumerate(lyrics):
        for j, char in enumerate(line):
            with lock:
                move(row_start + i * 2, col_start + j)
                sys.stdout.write(GREEN + char + RESET)
                sys.stdout.flush()
            time.sleep(0.1)
        time.sleep(0.6)

if __name__ == "__main__":
    clear_screen()
    print("\033[?25l", end="")  # Oculta el cursor
    time.sleep(1)

    t = threading.Thread(target=blink_lights, daemon=True)
    t.start()

    type_text()

    time.sleep(3)
    running = False
    t.join()

    with lock:
        print("\033[?25h", end="")  # Muestra el cursor de nuevo
        move(25, 1)
        print(RESET)