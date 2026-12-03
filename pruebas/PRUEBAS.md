# Pruebas

Cada prueba tiene sus teclas en [`entradas/`](entradas/) y una imagen del display al final en [`figuras/`](figuras/).

**En MARIE.js:** Input en **Unicode (UTF-16BE)**, Output en **Decimal**. Se pegan las teclas en el panel Inputs (sin espacios ni comentarios), luego Assemble y Run.

**Con el simulador:**

```
python3 scripts/simulador_marie.py src/snake.mas --archivo pruebas/entradas/03_comer_tres.txt
```

Las posiciones se escriben como (fila, columna). Al iniciar, la cabeza está en (7, 7) y la comida en (2, 5).

| # | Prueba | Teclas | Salidas (`OUTPUT`) | Resultado |
| --- | --- | --- | --- | --- |
| 0 | Inicio | — | `0` | Serpiente de 1 celda en (7, 7), comida en (2, 5) |
| 1 | Teclas inválidas y 4 direcciones | `x 7 W` + `w a s d` | `0` | x, 7 y W se ignoran; la cabeza da la vuelta y vuelve a (7, 7) |
| 2 | Comer un punto | `wwwwwaa` | `0 1` | Llega a (2, 5), largo 2, comida nueva en (4, 13) |
| 3 | Comer tres puntos | `wwwwwaa ssdddddddd ssssssssss aaaaaaaaa` | `0 1 2 3` | Largo 4, cabeza en (14, 4) |
| 4 | Moverse sin comer | prueba 3 + `w` | `0 1 2 3` | Cabeza en (13, 4); la cola avanza y el largo sigue en 4 |
| 5 | Giro de 180° rechazado | prueba 3 + `d` | `0 1 2 3` | Viene a la izquierda; `d` se rechaza y la cabeza sigue en (14, 4) |
| 6 | Celda que libera la cola | prueba 3 + `wdsawd` | `0 1 2 3` | Gira en un cuadrado de 2 × 2 entrando siempre donde estaba la cola, sin chocar |
| 7 | Choque con el cuerpo | prueba 3 + `wwdddd` + `saw` | `0 1 2 3 4 9999 4` | Come el 4.º punto (largo 5), hace una vuelta en U y choca con su cuerpo |
| 8 | Choque con la pared | `x W` + `wwwwwww` | `0 9999 0` | Sube desde la fila 7 y choca con la pared de arriba |
| 9 | Tablero completo | ver abajo | `0 1 8888 1` | No queda celda libre para la comida |

Las pruebas 7 y 8 también se corrieron en MARIE.js y dieron las mismas salidas y el mismo display que el simulador.

## Prueba 9: tablero completo

Llenar las 196 celdas jugando tomaría cientos de movimientos. Por eso [`scripts/prueba_tablero_completo.py`](../scripts/prueba_tablero_completo.py) ejecuta el programa hasta el primer `INPUT`, pinta de verde todas las celdas libres, pone la comida a la derecha de la cabeza y continúa con la tecla `d`. El programa come, `NuevaComida` no encuentra ninguna celda blanca después de 256 intentos e imprime `8888` y el puntaje.

```
python3 scripts/prueba_tablero_completo.py
```

## Imágenes

Negro: pared · Blanco: libre · Verde: serpiente · Rojo: comida

| Inicio | Después de comer 3 puntos | Celda de la cola |
| --- | --- | --- |
| ![](figuras/00_inicio.png) | ![](figuras/03_comer_tres.png) | ![](figuras/06_celda_de_la_cola.png) |

| Giro de 180° rechazado | Choque con el cuerpo | Choque con la pared |
| --- | --- | --- |
| ![](figuras/05_giro_180.png) | ![](figuras/07_choque_cuerpo.png) | ![](figuras/08_choque_pared.png) |

En el choque con la pared la cabeza se queda en la fila 1: la celda negra de la pared no se pinta.
