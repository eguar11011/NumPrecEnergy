#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C

ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
ITER=${ITER:-5}
ENERGY_PATH=${ENERGY_PATH:-/sys/class/powercap/intel-rapl:0/energy_uj}
RANGE_PATH="$(dirname -- "$ENERGY_PATH")/max_energy_range_uj"
OUTPUT_FILE=${OUTPUT_FILE:-"$ROOT/resultados/local/energia_$(date +%Y%m%d_%H%M%S).csv"}

error() {
  printf 'Error: %s\n' "$*" >&2
  exit 1
}

if [[ $# == 0 || $1 == --help || $1 == -h ]]; then
  echo "Uso: [ITER=5] [ENERGY_PATH=...] [OUTPUT_FILE=...] bash scripts/rapl_energia.sh programa.jl [...]"
  echo "Ejemplo: bash scripts/rapl_energia.sh experimentos/aritmetica/suma/*.jl"
  exit 0
fi

[[ $ITER =~ ^[1-9][0-9]*$ ]] || error "ITER debe ser un entero positivo."
for script in "$@"; do
  [[ -f $script ]] || error "No se encontró $script."
  case "$script" in
    *.jl)  programa=julia ;;
    *.py)  programa=python3 ;;
    *.cpp) programa=g++ ;;
    *) error "Extensión no admitida en $script." ;;
  esac
  command -v "$programa" >/dev/null || error "Falta $programa en el PATH."
done

leer_contador() {
  local valor
  [[ -r $1 ]] || error "No se puede leer $1. Consulta docs/rapl.md."
  valor=$(<"$1")
  [[ $valor =~ ^[0-9]+$ ]] || error "Lectura de energía inválida en $1."
  printf '%s' "$valor"
}

rango=$(leer_contador "$RANGE_PATH")
(( rango > 0 )) || error "El rango del contador debe ser positivo."
leer_contador "$ENERGY_PATH" >/dev/null
mkdir -p -- "$(dirname -- "$OUTPUT_FILE")"
(set -C; echo "timestamp,script,iteracion,tiempo_s,energia_j" > "$OUTPUT_FILE") ||
  error "No se pudo crear $OUTPUT_FILE. Elige una ruta nueva."

for script in "$@"; do
  nombre=$(basename -- "$script")
  case "$script" in
    *.jl)  comando=(julia "$script") ;;
    *.py)  comando=(python3 "$script") ;;
    *.cpp)
      bin="$ROOT/resultados/local/bin/${nombre%.cpp}"
      mkdir -p -- "$(dirname -- "$bin")"
      g++ -O2 -std=c++17 -march=native -pipe -o "$bin" "$script"
      comando=("$bin")
      ;;
  esac

  for ((i=1; i<=ITER; i++)); do
    inicio=$(leer_contador "$ENERGY_PATH")
    t0=$(date +%s.%N)
    "${comando[@]}" >/dev/null || error "Falló $nombre en la repetición $i."
    t1=$(date +%s.%N)
    fin=$(leer_contador "$ENERGY_PATH")

    delta=$((fin - inicio))
    if (( delta < 0 )); then
      delta=$((delta + rango))
    fi
    energia=$(awk -v d="$delta" 'BEGIN {printf "%.6f", d / 1000000}')
    tiempo=$(awk -v a="$t0" -v b="$t1" 'BEGIN {printf "%.6f", b - a}')
    printf '%s,"%s",%d,%s,%s\n' "$(date -Iseconds)" "${nombre//\"/\"\"}" "$i" "$tiempo" "$energia" >> "$OUTPUT_FILE"
    printf '%s  %d/%d  %s s  %s J\n' "$nombre" "$i" "$ITER" "$tiempo" "$energia"
  done
done

echo "Resultados guardados en $OUTPUT_FILE"
