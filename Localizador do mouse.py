import time
import pyautogui

print("Posicione o mouse sobre o elemento. O script capturará a posição em 3 segundos...")
time.sleep(3)
x, y = pyautogui.position()
print(f"Coordenadas capturadas -> x={x}, y={y}")