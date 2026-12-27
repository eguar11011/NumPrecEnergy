"""Calcula los promedios de cada programa en un CSV de rapl_energia.sh."""

import argparse
import csv
from collections import defaultdict
from statistics import mean


def resumir(archivo):
    grupos = defaultdict(list)
    with open(archivo, encoding="utf-8", newline="") as entrada:
        for fila in csv.DictReader(entrada):
            grupos[fila["script"]].append((float(fila["tiempo_s"]), float(fila["energia_j"])))

    if not grupos:
        raise SystemExit("El archivo no contiene mediciones.")

    print(f"{'Programa':32} {'Ejecuciones':>11} {'Tiempo (s)':>12} {'Energía (J)':>12}")
    for programa, datos in sorted(grupos.items()):
        tiempos, energias = zip(*datos)
        print(f"{programa:32} {len(datos):11d} {mean(tiempos):12.6f} {mean(energias):12.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", help="CSV generado por scripts/rapl_energia.sh")
    resumir(parser.parse_args().archivo)
