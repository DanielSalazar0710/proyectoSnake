# Snake in MARIE assembly

Turn-based Snake written entirely in **MARIE assembly** for the [MARIE.js](https://marie.js.org/) simulator and its 16 × 16 display, plus a **Python MARIE simulator** built to test the game automatically.

![Display at start](pruebas/figuras/00_inicio.png)

## Highlights

- Game logic with no high-level language: memory-mapped display, indirect addressing, array-based snake body, collision checks and free-cell food placement.
- Edge cases handled: 180° turns rejected, entering the cell the tail just freed, wall/body collision, full board (`8888`).
- **Test automation:** `simulador_marie.py` assembles and runs the program with a key script, prints the outputs and renders the display (text or PNG). 8 reproducible tests with inputs and screenshots in `pruebas/`.
- Documented as a short IEEE paper and a poster (`docs/`).

**Stack:** MARIE assembly · Python · Pillow

## Play

1. Open <https://marie.js.org/> and paste [`src/snake.mas`](src/snake.mas).
2. Set **Inputs** to *Unicode (UTF-16BE)*, open **Display**, then **Assemble** and **Run**.
3. Each turn type `w` `a` `s` `d`.

Outputs: `0` at start, the new score each time it eats, `9999` + score on collision, `8888` + score when the board is full.
`src/snake_bonus.mas` is a variant with bonus food worth 3 points.

## Test

```bash
python3 scripts/simulador_marie.py src/snake.mas --archivo pruebas/entradas/07_choque_cuerpo.txt
python3 scripts/prueba_tablero_completo.py
```

## Authors

Daniel Salazar · Martín Naranjo · Diogo Coral
