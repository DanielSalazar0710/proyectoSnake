#!/usr/bin/env python3
"""
Prueba del caso "tablero completo" (codigo 8888).

Llenar las 196 celdas jugando tomaria cientos de movimientos, asi que esta
prueba prepara el caso en memoria:
  1. Ejecuta src/snake.mas hasta el primer INPUT (tablero ya dibujado).
  2. Pinta de verde todas las celdas libres y pone la comida en (7, 8),
     justo a la derecha de la cabeza.
  3. Continua el programa con la tecla "d": la serpiente come, NuevaComida
     no encuentra ninguna celda blanca y el programa debe imprimir 8888 y
     el puntaje final.

El script solo cambia la memoria del display antes de jugar; la deteccion
del tablero completo la hace el programa MARIE.

Uso:  python3 scripts/prueba_tablero_completo.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simulador_marie as sim

ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "snake.mas")
with open(ruta) as f:
    texto = f.read()
mem, _ = sim.ensamblar(texto)

# direccion de la variable ComidaDir dentro del programa
direccion, comida_dir = 0, None
for cruda in texto.splitlines():
    l = sim.limpiar(cruda)
    if not l:
        continue
    if "," in l and l.split(",")[0].strip() == "ComidaDir":
        comida_dir = direccion
    direccion += 1

# 1. hasta el primer INPUT
inicio, _ = sim.ejecutar(mem, [])
pc = sim.ejecutar.pc_input

# 2. llenar el tablero: todo lo libre (y la comida) pasa a verde
for celda in range(0xF00, 0x1000):
    if mem[celda] in (sim.FONDO, sim.COMIDA):
        mem[celda] = sim.SERPIENTE
mem[0xF78] = sim.COMIDA          # comida a la derecha de la cabeza (7, 7)
mem[comida_dir] = 0xF78

# 3. continuar con la tecla d
salidas, fin = sim.ejecutar(mem, ["d"], pc=pc)
print(f"Salidas al inicio: {inicio}")
print(f"Salidas despues de 'd': {salidas}")
print(f"Termino por: {fin}")
print(sim.display(mem))
print("OK: tablero completo detectado" if salidas[-2:-1] == [8888] else "ERROR: no se imprimio 8888")
