"""Render the README charts from the historical means in resultados/resumen.csv."""

import csv
from pathlib import Path

from matplotlib.figure import Figure
from matplotlib.patches import Patch

RESULTS = Path(__file__).resolve().parents[1] / "resultados"
COLORS = {"32": "#1769A6", "64": "#C45A19", "Mixta": "#008476"}
INK = "#192F46"


def plot(rows, destination):
    """Draw one row per benchmark, with a shared zero baseline for each metric."""
    paired = len(rows[0][1]) == 2
    top = 0.92 if paired else 0.56
    height = top + len(rows) * (0.78 if paired else 0.55) + 0.42
    fig = Figure(figsize=(11, height), facecolor="white")
    axes = fig.subplots(1, 2, sharey=True)
    fig.subplots_adjust(left=0.212, right=0.99, bottom=0.42 / height,
                        top=1 - top / height, wspace=0.10)

    if paired:
        keys = [Patch(color=COLORS[b], label=f"{b}-bit") for b in ("32", "64")]
        fig.legend(handles=keys, loc="upper center", ncol=2, frameon=False,
                   fontsize=12, labelcolor=INK, handlelength=1.2, handletextpad=0.5)

    metrics = [("tiempo_medio_s", "Mean time (s)"), ("energia_media_j", "Mean energy (J)")]
    for ax, (metric, title) in zip(axes, metrics):
        ax.set_title(title, loc="left", fontsize=14, weight="bold", color=INK, pad=9)
        ax.spines[:].set_visible(False)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#DDE4EB", linewidth=0.7)
        ax.locator_params(axis="x", nbins=5)
        ax.tick_params(length=0, pad=6, labelsize=11, colors="#52667A")
        ax.tick_params(axis="y", pad=12, labelsize=12, colors=INK)
        ax.set_yticks(range(len(rows)), [name for name, _ in rows])
        ax.set_ylim(len(rows) - 0.5, -0.5)
        maximum = max(float(d[metric]) for _, group in rows for d in group)
        ax.set_xlim(0, maximum * 1.34)

        for i, (_, group) in enumerate(rows):
            if i:
                ax.axhline(i - 0.5, color="#E5EAF0", linewidth=0.8)
            for j, record in enumerate(group):
                value = float(record[metric])
                y = i + ((j - 0.5) * 0.36 if paired else 0)
                bits = record["tipo"].removeprefix("Int").removeprefix("Float")
                ax.barh(y, value, height=0.29 if paired else 0.53, color=COLORS[bits])
                ax.annotate(f"{value:.4f}", (value, y), xytext=(5, 0),
                            textcoords="offset points", va="center", color=INK, fontsize=11,
                            bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})

    fig.savefig(RESULTS / destination, dpi=160)


def main():
    with (RESULTS / "resumen.csv").open(encoding="utf-8", newline="") as source:
        data = {(row["experimento"], row["tipo"]): row for row in csv.DictReader(source)}

    arithmetic = []
    operations = [("Suma", "addition"), ("Multiplicacion", "multiplication"), ("Division", "division")]
    for kind, label in [("Int", "Integer"), ("Float", "Float")]:
        for key, name in operations:
            group = [data[key, kind + bits] for bits in ("32", "64")]
            arithmetic.append((f"{label} {name}", group))
    plot(arithmetic, "aritmetica/arithmetic_means.png")
    plot([(kind, [data["Primos", kind]]) for kind in ("Int32", "Int64")],
         "primos/integer_prime_means.png")
    plot([("Float32", [data["LU", "Float32"]]),
          ("Float64", [data["LU", "Float64"]]),
          ("Mixed precision", [data["LU", "Mixta"]])],
         "lu/lu_means.png")


if __name__ == "__main__":
    main()
