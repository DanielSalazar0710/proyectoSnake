# Snake en MARIE

Proyecto de la materia **Organización de Computadores** (Universidad San Francisco de Quito).
Versión por turnos del juego Snake escrita en lenguaje ensamblador de **MARIE**, para el simulador **[MARIE.js](https://marie.js.org/)** y su display de 16 × 16.

**Integrantes:** Daniel Salazar, Martín Naranjo, Diogo Coral

![Display al iniciar](pruebas/figuras/00_inicio.png)

## Cómo jugar

1. Abrir <https://marie.js.org/> y pegar el contenido de [`src/snake.mas`](src/snake.mas).
2. En el panel **Inputs**, poner el formato en **Unicode (UTF-16BE)**. El **Output** se deja en **Decimal**.
3. Abrir el panel **Display**, presionar **Assemble** y luego **Run**.
4. En cada turno escribir una tecla en minúscula:

| Tecla | Dirección |
| --- | --- |
| `w` | Arriba |
| `a` | Izquierda |
| `s` | Abajo |
| `d` | Derecha |

Cualquier otra tecla se ignora y se vuelve a pedir. En el panel Inputs se pueden escribir varias teclas seguidas (por ejemplo `wwaa`): cada letra es un `INPUT`.

## Reglas implementadas

- La serpiente empieza con 1 celda en la fila 7, columna 7 (`0F77`), sin dirección inicial.
- Avanza una celda por turno. Al comer crece una celda y el puntaje sube en 1; al moverse sin comer mantiene su largo.
- La comida aparece en una celda libre, nunca sobre la serpiente.
- Se rechaza el giro de 180° cuando la serpiente mide más de 1 celda.
- Entrar en la celda que la cola acaba de liberar es válido.
- La partida termina al chocar con la pared o con el propio cuerpo, o cuando no queda celda libre para la comida.

## Colores

| Elemento | Color | Valor (RGB 5-5-5) |
| --- | --- | --- |
| Celda libre | Blanco | `7FFF` |
| Pared (borde del tablero) | Negro | `0000` |
| Serpiente | Verde | `03E0` |
| Comida | Rojo | `7C00` |

El borde del display es pared, así que la serpiente se mueve en las 14 × 14 celdas de adentro.

## Salidas (`OUTPUT`)

| Momento | Salida |
| --- | --- |
| Al iniciar | `0` |
| Cada vez que come | el nuevo puntaje |
| Fin por choque | `9999` y luego el puntaje final |
| Fin por tablero completo | `8888` y luego el puntaje final |

## Estructura del repositorio

```
src/snake.mas                      programa del juego (lo que se carga en MARIE.js)
docs/proyectoSnake.pdf             short paper (formato IEEE)
docs/poster.pdf                    póster del proyecto
docs/EXPLICACION_CODIGO.md         explicación del código, sección por sección
docs/HISTORIAL_Y_DECISIONES.md     versiones del proyecto y decisiones tomadas
pruebas/PRUEBAS.md                 pruebas realizadas, con entradas, salidas e imágenes
pruebas/entradas/*.txt             teclas de cada prueba
pruebas/figuras/*.png              display al final de cada prueba
scripts/simulador_marie.py         simulador de MARIE para repetir las pruebas
scripts/prueba_tablero_completo.py prueba del caso de tablero completo
```

## Herramientas de apoyo

Toda la lógica del juego está en [`src/snake.mas`](src/snake.mas). Los scripts de Python solo sirven para probar:

- **`simulador_marie.py`** ensambla y ejecuta el programa con una lista de teclas, muestra las salidas y dibuja el display en texto (o en PNG con `--png`, usando Pillow).

  ```
  python3 scripts/simulador_marie.py src/snake.mas --archivo pruebas/entradas/07_choque_cuerpo.txt
  ```

- **`prueba_tablero_completo.py`** llena el display en memoria antes de jugar para comprobar el código `8888`, porque llenar las 196 celdas jugando tomaría cientos de movimientos.

Las mismas pruebas se pueden repetir en MARIE.js pegando las teclas de cada archivo en el panel Inputs.
