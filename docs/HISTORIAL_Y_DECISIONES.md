# Historial de cambios y toma de decisiones

## Versiones

### v0.1 — Bosquejo inicial (23 de noviembre de 2026)

Primera versión para mostrar la propuesta en clase.

- Solo existía la cabeza (una celda verde) sobre un fondo negro.
- Entrada con números en modo Decimal: 1 arriba, 2 abajo, 3 izquierda, 4 derecha.
- La posición se guardaba como `Fila` y `Col` por separado, y la dirección en el display se calculaba con una subrutina que sumaba 16 tantas veces como indicaba `Fila` (MARIE no multiplica).
- Las paredes se detectaban comparando `Fila` y `Col` con 0 y 15.
- Un solo punto de comida fijo en `0F8A`. Al comerlo se sumaba 1 al puntaje.
- Al chocar se imprimía `9999` y el puntaje.

### v0.2 — Controles W A S D y comida en otra celda (24 de noviembre de 2026)

- Los controles pasaron a letras con el Input en modo **Unicode**.
- Al comer, la comida aparece en otra celda usando un número pseudoaleatorio `Azar`, que suma 37 con cada tecla. Si la celda está ocupada se prueba otra.

### v1.0 — Versión final (diciembre de 2026)

Rediseñamos el programa completo para agregar el cuerpo de la serpiente:

- **Fondo blanco y borde negro:** el borde del display pasó a ser la pared.
- **Posición como dirección del display:** `Posicion` guarda directamente la dirección de la celda y `Direccion` guarda el desplazamiento (−16, +16, −1, +1).
- **Detección por color:** el tipo de celda (pared, comida, cuerpo o libre) se decide leyendo su color.
- **Cuerpo en un arreglo** desde `0800`, con `Longitud`.
- **Crecimiento** al comer y **choque con el propio cuerpo**.
- **Fin del juego** con la variable `END`.
- **Controles** `w a s d` en minúscula.

Después agregamos cuatro mejoras para cumplir todos los requisitos:

1. Mostrar el puntaje `0` con `OUTPUT` al iniciar.
2. Permitir entrar en la celda que la cola libera en ese mismo movimiento.
3. Rechazar el giro de 180° solo cuando la serpiente mide más de 1 celda.
4. Imprimir un código antes del puntaje final: `9999` por choque y `8888` por tablero completo.

También quitamos una instrucción del inicio que pintaba un punto rojo en `0F7B`: el fondo blanco se pintaba encima y no tenía efecto.

## Decisiones

### Usar el display como mapa

**Alternativa:** recorrer el arreglo del cuerpo en cada turno para saber si la cabeza choca.
**Decisión:** leer el color de la celda nueva con `LoadI`. Una sola lectura dice si es pared, comida, cuerpo o libre, y también sirve para saber si una celda está libre al poner la comida.

### Posición como dirección del display, no fila y columna

En la v0.1 usamos `Fila` y `Col` porque revisar las paredes era comparar con 0 y 15. Pero cada vez que había que pintar se necesitaba un bucle para multiplicar la fila por 16. En la versión final guardamos la dirección directamente: moverse es una suma y las paredes se detectan por color, porque el borde está pintado de negro.

### Paredes negras en el borde

Al pintar el borde de negro, la serpiente juega en 14 × 14 celdas en vez de 16 × 16. A cambio, el choque con la pared es igual que cualquier otra revisión de color y no hacen falta comparaciones de fila y columna.

### Cuerpo como arreglo que se desplaza

En la propuesta inicial pensamos en una cola circular con índices de cabeza y de cola, que no necesita copiar el arreglo. Elegimos un arreglo simple donde `Cuerpo[0]` es la cola y `Cuerpo[Longitud − 1]` la cabeza: en cada movimiento sin comer se copian todos los segmentos una posición hacia adelante. Es más lento cuando la serpiente es larga, pero es más fácil de entender y de modificar, que era lo más importante para nosotros.

### Comida pseudoaleatoria en vez de tabla fija

El enunciado permite una secuencia fija de posiciones. Preferimos un generador aditivo (`Azar = (Azar + 37) mod 256`) porque necesita menos memoria que una tabla y la comida aparece en lugares distintos según cómo juegue cada persona. Como 37 es impar, recorre las 256 celdas antes de repetirse, y eso también sirve para detectar el tablero completo: si en 256 intentos no hay celda blanca, no queda lugar.

### Controles con letras

El enunciado sugiere 1, 2, 3 y 4. Elegimos `w a s d` porque es la convención de los juegos de computadora y se escribe más rápido en el panel Inputs (varias letras seguidas son varios `INPUT`). Para volver a 1–4 basta con cambiar las constantes `W`, `A`, `S` y `D` por 1, 3, 2 y 4 y poner el Input en modo Decimal.

### Celda que libera la cola

Revisamos el choque antes de borrar la cola. Por eso, si la celda nueva es verde, se compara con `Cuerpo[0]`: si es la cola, el movimiento es válido porque esa celda se libera en el mismo turno. Si se come, la cabeza va a una celda roja y nunca llega a esta revisión, así que la cola se queda en su lugar como pide el enunciado.

### Giro de 180°

Con una sola celda no hay cuerpo con el que chocar, así que el giro se permite. El chequeo de `Longitud` se agregó en cada una de las cuatro direcciones para que sea fácil de seguir en el código.

### Códigos de fin

`9999` para choque y `8888` para tablero completo, seguidos del puntaje final. Elegimos números que no se pueden confundir con un puntaje real (el máximo posible es 195).

## Herramientas

- **MARIE.js** para ejecutar y probar el juego.
- **`scripts/simulador_marie.py`**: simulador de MARIE en Python para repetir las pruebas rápidamente y generar las imágenes del display. No contiene lógica del juego.
- **`scripts/prueba_tablero_completo.py`**: prepara en memoria un tablero lleno para probar el código `8888`.
- **Overleaf** para el short paper ([`proyectoSnake.pdf`](proyectoSnake.pdf)).
