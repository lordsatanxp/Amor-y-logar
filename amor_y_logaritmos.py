#!/usr/bin/env python3
"""Calculadora de Amor y logaritmos: modelo exploratorio de intervalos de edad."""
import argparse
import json
import math
from datetime import datetime
from pathlib import Path


def calcular_k(a: float, b: float) -> float:
    if not (math.isfinite(a) and math.isfinite(b)) or a < 18 or b <= a:
        raise ValueError("Se requiere a >= 18 y b > a; ambos deben ser finitos.")
    return ((b / a) - 1.0) / math.log(a)


def limites_para_edad(x: float, k: float):
    if not (math.isfinite(x) and math.isfinite(k)) or x < 18:
        raise ValueError("La edad debe ser finita y >= 18; k debe ser finito.")
    denom = 1.0 + k * math.log(x)
    if denom <= 0:
        raise ValueError("El denominador 1 + k*ln(x) debe ser positivo.")
    superior = x * denom
    inferior_sin_tope = x / denom
    inferior = max(18.0, inferior_sin_tope)
    nota = "El límite inferior se ajustó a 18." if inferior_sin_tope < 18 else None
    return inferior, superior, nota


def main():
    parser = argparse.ArgumentParser(description="Calculadora del modelo logarítmico.")
    parser.add_argument("--a", type=float, help="Edad de referencia (>=18).")
    parser.add_argument("--b", type=float, help="Límite superior elegido (>a).")
    parser.add_argument("--edad", type=float, help="Edad que se desea analizar (>=18).")
    parser.add_argument("--json", action="store_true", help="Exporta tabla de edades a JSON.")
    args = parser.parse_args()

    try:
        a = args.a if args.a is not None else float(input("Edad de referencia a (>=18): "))
        b = args.b if args.b is not None else float(input("Límite superior elegido b (>a): "))
        x = args.edad if args.edad is not None else float(input("Edad que deseas analizar (>=18): "))
        k = calcular_k(a, b)
        inferior, superior, nota = limites_para_edad(x, k)
    except (ValueError, OverflowError) as exc:
        parser.error(str(exc))

    print("\\nAMOR Y LOGARITMOS")
    print(f"a = {a:g} | b = {b:g} | edad = {x:g}")
    print(f"k = {k:.8f}")
    print(f"Intervalo calculado: {inferior:.2f} - {superior:.2f} años")
    if nota:
        print(nota)
    print("\\nNota: el límite inferior es una aproximación, no la inversa exacta.")
    print("Este modelo es exploratorio; no determina por sí mismo la idoneidad ética de una relación.")

    if args.json:
        tabla = []
        for edad in range(18, 76):
            lo, hi, _ = limites_para_edad(float(edad), k)
            tabla.append({"edad": edad, "minimo": lo, "maximo": hi})
        salida = Path(f"resultados_modelo_{datetime.now():%Y%m%d_%H%M%S}.json")
        salida.write_text(json.dumps({"a": a, "b": b, "k": k, "tabla": tabla},
                                     ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Tabla exportada en: {salida}")


if __name__ == "__main__":
    main()
