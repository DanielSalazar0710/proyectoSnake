# Explicación del código

Este documento explica [`src/snake.mas`](../src/snake.mas) sección por sección. Las secciones están numeradas igual que en el código (1 a 22).

## Repaso rápido de MARIE

- Hay un solo registro de trabajo: el **AC** (acumulador). Casi todo es `Load` (traer a AC), operar (`Add`, `Subt`) y `Store` (guardar).
- `Skipcond 400` salta la siguiente instrucción si **AC = 0**; `Skipcond 800` si **AC > 0**; `Skipcond 000` si **AC < 0**.
- `LoadI X` / `StoreI X` leen o escriben en la dirección que está **guardada dentro de** `X` (indirecto). Así se lee y se pinta una celda del display.
- `JnS Sub` guarda la dirección de regreso en la primera palabra de `Sub` (por eso las subrutinas empiezan con `HEX 0000`) y `JumpI Sub` regresa.

## Idea principal: el display es el mapa

En vez de guardar aparte qué hay en cada celda, usamos el **color** del display:

| Color | Significa |
| --- | --- |
| Blanco `7FFF` | celda libre |
| Negro `0000` | pared |
| Verde `03E0` | serpiente |
| Rojo `7C00` | comida |

Antes de mover, se lee el color de la celda a la que va la cabeza con `LoadI Posicion` y con eso se decide si es pared, comida, cuerpo o libre.

Además, la posición se guarda directamente como **dirección del display** (`0F00 + 16·fila + columna`). Así moverse es solo sumar: `−16` arriba, `+16` abajo, `−1` izquierda, `+1` derecha. No hace falta multiplicar.

## Idea general del programa

```
pintar fondo blanco y paredes negras
pintar la cabeza en 0F77 y guardarla en Cuerpo[0]
poner la primera comida; OUTPUT 0
repetir:
    leer tecla; avanzar Azar
    si no es w, a, s, d: volver a leer
    si es el giro de 180 y Longitud > 1: volver a leer
    Direccion = desplazamiento de la tecla
    Posicion = Posicion + Direccion
    color = M[Posicion]
    si negro: choque
    si rojo: crecer, puntaje + 1, OUTPUT, pintar cabeza, NuevaComida
    si verde y no es la cola: choque
    si no: borrar la cola y correr el arreglo
    guardar la cabeza al final del arreglo y pintarla
    si END = 0: OUTPUT CodigoFin, OUTPUT puntaje, Halt
```

## Secciones 1 y 2. Fondo y paredes

Se carga el color una sola vez (`Load Blanco` o `Load Negro`) y se guarda con `Store` en cada dirección. Primero se pintan de blanco las 14 × 14 celdas de adentro (filas y columnas 1 a 14) y después de negro el borde (fila 0, fila 15, columna 0 y columna 15).

Escribirlo celda por celda es largo, pero es directo de leer y de cambiar: para mover una pared basta con cambiar las direcciones de esa lista.

## Sección 3. Inicializar la serpiente

```
Load Verde
StoreI Posicion     / pinta la celda 0F77
Load Posicion
StoreI Cuerpo       / Cuerpo[0] = 0F77
```

`Cuerpo` vale `0800`, así que `StoreI Cuerpo` escribe en la memoria `0800`, que es el primer elemento del arreglo de la serpiente.

## Sección 4. Primera comida y puntaje inicial

Se llama a `NuevaComida` (sección 16) y se hace `Output` del puntaje (`0`).

## Sección 5. Leer la tecla

```
Loop, Input          / AC = código ASCII de la tecla
      Store Tecla
      JnS AvanzarAzar
```

Con el Input de MARIE.js en **Unicode**, cada letra llega como su código ASCII. Cada tecla también avanza el número pseudoaleatorio, así el lugar de la próxima comida depende de cómo juega cada persona.

## Sección 6. Qué tecla es

Se le resta a `Tecla` el código de cada letra (`w` = 119, `a` = 97, `s` = 115, `d` = 100). Si la resta da 0, `Skipcond 400` salta el `Jump` al siguiente caso y se llega al salto de esa dirección:

```
Load Tecla
Subt W          / Tecla - 119
Skipcond 400    / si dio 0 era w ...
Jump RevisarA   / ... y se salta este Jump
Jump Arriba     / ... para llegar aquí
```

Si no es ninguna de las cuatro, el último caso hace `Jump Loop`: se pide otra tecla **sin mover nada**.

## Sección 7. Asignar la dirección y rechazar el giro de 180°

`Direccion` guarda cuánto cambia `Posicion` en cada paso. Antes de cambiarla se revisa si la tecla pide ir justo al revés de lo que se viene moviendo:

| Tecla | Nueva dirección | Es 180° si `Direccion` era |
| --- | --- | --- |
| `w` | −16 | +16 (venía bajando) |
| `s` | +16 | −16 (venía subiendo) |
| `a` | −1 | +1 (venía a la derecha) |
| `d` | +1 | −1 (venía a la izquierda) |

El giro de 180° solo se rechaza si la serpiente mide más de 1 celda, como pide el enunciado:

```
Arriba, Load Direccion
        Subt Mas16          / venía bajando?
        Skipcond 400
        Jump PermitirArriba / no: se permite
        Load Longitud       / sí: revisar el largo
        Subt UNO
        Skipcond 400        / Longitud = 1: se permite
        Jump Loop           / Longitud > 1: rechazado, pedir otra tecla
```

Al inicio `Direccion` vale 0, así que el primer movimiento puede ser cualquiera.

## Sección 8. Nueva posición

`Posicion = Posicion + Direccion`. Como `Posicion` es una dirección del display, no hace falta pasar por fila y columna.

## Sección 9. Qué hay en la celda nueva

Se lee el color con `LoadI Posicion` y se compara restando:

1. **Negro** → pared → `Colision`.
2. **Rojo** → comida → `Comer`.
3. **No verde** (blanco) → `Normal`.
4. **Verde** → hay un segmento. Se compara con la cola, `Cuerpo[0]`:
   - si es la cola, el movimiento es válido (`Normal`), porque en este mismo turno la cola se borra;
   - si no, es choque con el cuerpo (`Colision`).

```
LoadI Cuerpo     / AC = posición de la cola
Store Cola
Load Posicion
Subt Cola        / ¿la cabeza va a la cola?
Skipcond 400
Jump Colision    / no: choque
Jump Normal      / sí: válido
```

## Sección 10. Movimiento normal (sin comer)

El arreglo `Cuerpo` empieza en `0800`. `Cuerpo[0]` es la cola y `Cuerpo[Longitud − 1]` es la cabeza; cada elemento guarda la dirección del display de un segmento.

1. **Borrar la cola:** `Cola = Cuerpo[0]` y se pinta de blanco.
2. **Correr el arreglo:** con dos punteros (`Lectura` en `Cuerpo[1]`, `Escritura` en `Cuerpo[0]`) se copia `Cuerpo[i] = Cuerpo[i + 1]` `Longitud − 1` veces. El que era el segundo segmento pasa a ser la cola.
3. Luego se salta a `NuevaCabeza` (sección 12).

## Sección 11. Comer y crecer

1. `Longitud + 1`.
2. `Score + 1` y `Output` del nuevo puntaje.
3. Se pinta la cabeza de verde **antes** de buscar la comida nueva, para que `NuevaComida` vea esa celda ocupada.
4. `JnS NuevaComida`.
5. Se salta a `NuevaCabeza`. La cola **no** se borra ni se corre el arreglo, por eso la serpiente crece una celda.

## Sección 12. Agregar la nueva cabeza

```
Escritura = Cuerpo + Longitud - 1
M[Escritura] = Posicion       / Cuerpo[Longitud - 1] = cabeza
M[Posicion]  = Verde          / pintar la cabeza
```

La usan tanto `Normal` como `Comer`. Después se va a `Verificar`.

## Secciones 13 y 14. Colisión y fin del juego

`END` vale 1 mientras se juega. Al chocar:

```
Colision, Load CodigoChoque
          Store CodigoFin     / 9999
          Load Negro          / Negro vale 0
          Store END           / END = 0
```

`Verificar` se ejecuta al final de cada turno. Si `END` sigue en 1 vuelve a `Loop`. Si es 0, imprime `CodigoFin` (9999 por choque u 8888 por tablero completo), luego el puntaje final, y termina con `Halt`.

## Sección 15. Generador pseudoaleatorio (`AvanzarAzar`)

MARIE no tiene números aleatorios. Usamos `Azar` (0 a 255):

```
Azar = Azar + 37
si Azar - 256 >= 0: Azar = Azar - 256
```

En código, `Subt TotalCeldas` deja `Azar − 256` en el AC; `Skipcond 000` se salta el `Store` si es negativo y, si no, guarda el valor ya reducido. Como 37 es impar, `Azar` pasa por los 256 valores antes de repetirse.

## Sección 16. Nueva comida (`NuevaComida`)

1. `Intentos = 256`.
2. Se avanza `Azar` y se prueba la celda `0F00 + Azar`.
3. Si la celda es **blanca**, se pinta de rojo y se regresa.
4. Si no (pared o serpiente), se resta 1 a `Intentos` y se prueba otra.
5. Si `Intentos` llega a 0, no queda ninguna celda libre: se guarda `CodigoFin = 8888` y `END = 0`. El juego termina en el `Verificar` de ese turno.

## Secciones 17 a 22. Datos

| Sección | Contenido |
| --- | --- |
| 17. Variables del juego | `END`, `Score`, `Posicion`, `Direccion`, `Tecla`, `Longitud`, `CodigoFin` |
| 18. Arreglo de la serpiente | `Cuerpo` (`0800`), `Cola`, `Lectura`, `Escritura`, `Contador` |
| 19. Comida | `Azar`, `PasoAzar` (37), `TotalCeldas` (256), `PrimerPixel` (`0F00`), `ComidaDir`, `Intentos` |
| 20. Colores | `Negro`, `Blanco`, `Rojo`, `Verde` |
| 21. Controles | `W` (119), `A` (97), `S` (115), `D` (100) |
| 22. Constantes | `Menos16`, `Menos1`, `Mas16`, `UNO`, `CodigoChoque` (9999), `CodigoLleno` (8888) |

Los datos van al final del programa para que nunca se ejecuten como instrucciones. El programa ocupa las direcciones `000` a `1DF`, así que no se cruza con el arreglo (`0800` en adelante) ni con el display (`0F00` a `0FFF`).

## Dónde cambiar cosas

| Si se quiere… | Se cambia… |
| --- | --- |
| Otra posición inicial | `Posicion` (sección 17), con una celda que no sea pared |
| Otros colores | Sección 20 (formato RGB 5-5-5) |
| Otras teclas | `W`, `A`, `S`, `D` en la sección 21 (código ASCII) |
| Que la comida salga en otros lugares | `PasoAzar` (un número impar) o el valor inicial de `Azar` |
| Más puntos por comida | El `Add UNO` del puntaje en la sección 11 |
| Otro código de fin | `CodigoChoque` o `CodigoLleno` en la sección 22 |
| Agregar un obstáculo | Pintar de negro una celda más en la sección 2: la sección 9 ya la trata como pared |
