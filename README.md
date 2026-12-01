# Advent of Code 2026

Soluciones en Python, un módulo por día, con un runner mínimo y tests automáticos
contra los ejemplos del enunciado.

## Requisitos

- Python 3.12 (fijado en `.mise.toml`; si usás mise, `mise install`)
- `pytest` y `ruff` solo para desarrollo

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Uso

```bash
python -m aoc new 1          # crea days/day01.py e inputs/day01_example.txt
python -m aoc fetch 1        # descarga inputs/day01.txt (requiere AOC_SESSION)
python -m aoc 1              # ejecuta ambas partes con el input real
python -m aoc 1 -e           # ejecuta con inputs/day01_example.txt
python -m aoc 1 -e 2         # usa inputs/day01_example_2.txt
python -m aoc 1 -p 2         # solo la parte 2
python -m aoc 1-5            # varios días o rangos
python -m aoc                # todos los días implementados
pytest                       # valida los ejemplos con EXAMPLE_ANSWER_*
```

## Estructura

```
.
├── aoc/                 # runner, CLI, scaffolding y descarga de inputs
├── days/
│   ├── day01.py         # una solución por día
│   └── ...
├── inputs/
│   ├── day01.txt        # input real (ignorado por git)
│   └── day01_example.txt
├── tests/
│   └── test_examples.py
├── .env                 # AOC_SESSION (ignorado por git)
└── pyproject.toml
```

## Convención de cada día

Cada módulo en `days/` expone `part1(data: str)` y `part2(data: str)`. El runner
se encarga de leer el input y medir tiempos. Para que `pytest` valide el ejemplo,
completá las respuestas esperadas:

```python
EXAMPLE_ANSWER_1 = 42
EXAMPLE_ANSWER_2 = 123

def part1(data: str) -> int | str:
    ...

def part2(data: str) -> int | str:
    ...
```

Si `EXAMPLE_ANSWER_*` queda en `None`, ese test se saltea.

## Inputs

Los inputs reales no se versionan (ver `.gitignore`); los `*_example*.txt` sí.
Para descargarlos automáticamente, copiá `.env.example` a `.env` y pegá la cookie
`session` de adventofcode.com. También podés exportar `AOC_SESSION` en el shell o
copiar el input a mano en `inputs/dayNN.txt`.

El año se toma del calendario (o de `AOC_YEAR` si lo definís).

## Notas

- No compartas los inputs ni tus respuestas: Advent of Code lo pide explícitamente.
- `python -m aoc new` no pisa módulos existentes salvo que uses `--force`.
