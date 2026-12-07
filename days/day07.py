"""Advent of Code 2026 - day 07."""

from math import prod, gcd

from aoc.types import Answer

ANSWER_1: Answer | None = None
ANSWER_2: Answer | None = None

"""
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

def part1(data: str) -> Answer:
    instructions = data.splitlines()
    instruction_list = []
    shovel = None
    while True:
        for instruction in instructions:
            if "is at" in instruction:
                point, rest = instruction.split("is at")
                point = point.strip()
                already_here = any(instruction_map.get("point") == point for instruction_map in instruction_list)
                if already_here:
                    continue
                x, y = rest.split(",")
                instruction_list.append({"point": point, "x": int(x), "y": int(y)})
            if "from" in instruction:
                left, from_point = instruction.split("from")
                from_point = from_point.strip()
                point, delta = left.split("is")
                point = point.strip()
                already_here = any(instruction_map.get("point") == point for instruction_map in instruction_list)
                if already_here:
                    continue
                x, y = delta.split(",")
                # Check if we already have info of from_point
                match = next((instruction_map for instruction_map in instruction_list if instruction_map["point"] == from_point), None)
                if match:
                    instruction_list.append(
                        {
                            "point": point,
                            "x": match["x"] + int(x),
                            "y": match["y"] + int(y),
                        }
                    )
            elif "between" in instruction:
                left, pair = instruction.split("between")
                point = left.rsplit(" is", 1)[0].strip()
                already_here = any(instruction_map.get("point") == point for instruction_map in instruction_list)
                if already_here:
                    continue
                from_point, to_point = pair.split("and")
                from_point = from_point.strip()
                to_point = to_point.strip()
                # Check if we already have info of from and to point
                match_from = next((instruction_map for instruction_map in instruction_list if instruction_map["point"] == from_point), None)
                match_to = next((instruction_map for instruction_map in instruction_list if instruction_map["point"] == to_point), None)
                if match_from is not None and match_to is not None:
                    instruction_list.append(
                        {
                            "point": point,
                            "x": (match_from["x"] + match_to["x"]) // 2,
                            "y": (match_from["y"] + match_to["y"]) // 2,
                        }
                    )
        i_know_shovel = next((instruction_map for instruction_map in instruction_list if instruction_map["point"] == "SHOVEL"), None)
        if i_know_shovel is not None:
            shovel = i_know_shovel
            break
    return shovel


def part2(data: str) -> Answer:
    """ 
    HIJOS DE PUTA, y yo contento porque habia resuelto la parte 1 jajajajaja
    Por qué part2 se queda colgado:
    No es un bug de parseo ni de nombres. part2 es idéntico a part1 salvo que busca "X", y "X" sí es un punto real del input:
    X is -184,+196 from MFDHC
    El bucle no termina porque la información de X no es alcanzable por propagación hacia delante. Tu algoritmo solo sabe calcular un punto cuando todas sus entradas ya están resueltas. X depende de MFDHC, que nunca aparece como salida de otra regla, así que esa cadena se corta y X jamás se añade a instruction_list.
    Pero X sí está determinado por el sistema global, solo que de forma no local. Ese es el cambio de mentalidad de la parte 2.
    El ejemplo que lo demuestra
    En tu input hay dos reglas con exactamente el mismo desplazamiento:
    BQN is -184,+196 from MFDHC
    X   is -184,+196 from MFDHC
    Escritas como ecuaciones:
    BQN - MFDHC = (-184, 196)
    X   - MFDHC = (-184, 196)
    Restando la primera de la segunda:
    X - BQN = (0, 0)   =>   X = BQN
    Y BQN sí aparece definido de otra forma (BQN is between WKBV and CJ) y acaba resolviéndose. Por tanto X es único, pero solo lo ves si combinas dos ecuaciones. Tu propagación hacia delante nunca resta dos reglas, por eso no lo encuentra.
    Eso es exactamente lo que avisaba el enunciado: "hay muchas instrucciones no relacionadas", y la solución de la parte 2 es álgebra lineal, no recorrer dependencias.
    """
    # --- Part 2: every instruction is a linear equation ---------------------------
    #
    #   A is at x0,y0         ->  1*A              = (x0, y0)
    #   Y is dx,dy from X     ->  1*Y - 1*X        = (dx, dy)
    #   Z is between A and B  ->  2*Z - 1*A - 1*B  = (0, 0)
    #
    # The coefficients are identical for x and y, so each equation keeps both
    # right-hand sides. We solve the whole system with exact integer Gaussian
    # elimination, preferring any pivot except the target so that "X" is only
    # isolated as the very last variable.

    def _to_equation(instruction: str) -> dict:
        if "is at" in instruction:
            point, rest = instruction.split("is at")
            point = point.strip()
            x, y = rest.split(",")
            return {"coeffs": {point: 1}, "x": int(x), "y": int(y)}
        if "from" in instruction:
            left, from_point = instruction.split("from")
            from_point = from_point.strip()
            point, delta = left.split("is")
            point = point.strip()
            x, y = delta.split(",")
            return {"coeffs": {point: 1, from_point: -1}, "x": int(x), "y": int(y)}
        left, pair = instruction.split("between")
        point = left.rsplit(" is", 1)[0].strip()
        from_point, to_point = pair.split("and")
        from_point = from_point.strip()
        to_point = to_point.strip()
        return {"coeffs": {point: 2, from_point: -1, to_point: -1}, "x": 0, "y": 0}


    def _normalize(coeffs: dict, x: int, y: int) -> dict:
        g = 0
        for value in coeffs.values():
            g = gcd(g, value)
        g = gcd(g, gcd(x, y))
        if g == 0:
            return {"coeffs": {}, "x": 0, "y": 0}
        return {
            "coeffs": {name: value // g for name, value in coeffs.items() if value // g != 0},
            "x": x // g,
            "y": y // g,
        }


    def _reduce(equation: dict, basis: dict) -> dict:
        coeffs, x, y = dict(equation["coeffs"]), equation["x"], equation["y"]
        while True:
            pivot = next((name for name in coeffs if name in basis), None)
            if pivot is None:
                return {"coeffs": coeffs, "x": x, "y": y}

            pivot_eq = basis[pivot]
            a, b = coeffs[pivot], pivot_eq["coeffs"][pivot]
            g = gcd(a, b)
            factor, pivot_factor = b // g, a // g

            new_coeffs = {name: value * factor for name, value in coeffs.items()}
            for name, value in pivot_eq["coeffs"].items():
                new_coeffs[name] = new_coeffs.get(name, 0) - pivot_factor * value
            x = x * factor - pivot_eq["x"] * pivot_factor
            y = y * factor - pivot_eq["y"] * pivot_factor

            equation = _normalize(new_coeffs, x, y)
            coeffs, x, y = equation["coeffs"], equation["x"], equation["y"]

    instructions = data.splitlines()
    target = "X"
    basis = {}
    for instruction in instructions:
        equation = _reduce(_to_equation(instruction), basis)
        if not equation["coeffs"]:
            continue
        names = list(equation["coeffs"])
        pivot = next((name for name in names if name != target), names[0])
        basis[pivot] = equation

    if target not in basis:
        return "X not found"
    equation = basis[target]
    coefficient = equation["coeffs"][target]
    return f"{equation['x'] // coefficient},{equation['y'] // coefficient}"