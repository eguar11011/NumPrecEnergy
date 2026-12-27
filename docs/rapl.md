# Medir energía con RAPL

RAPL (*Running Average Power Limit*) expone contadores de energía por zona del procesador. El [script de medición](../scripts/rapl_energia.sh) lee una zona de Linux antes y después de ejecutar cada programa.

Una lectura de `package-0` incluye la actividad de los demás procesos en ese paquete. Quedan fuera otros paquetes y la GPU NVIDIA dedicada. El tiempo incluye el arranque de Julia, la compilación, el cálculo y la escritura de archivos.

## 1. Identificar la zona

Se necesita Linux con la interfaz `powercap`, Bash, GNU `date`, `awk` y el intérprete o compilador del programa. Ejecuta los comandos desde la raíz del repositorio.

```bash
for zona in /sys/class/powercap/*; do
    [ -e "$zona/energy_uj" ] || continue
    printf '%s  %s\n' "$(cat "$zona/name")" "$zona/energy_uj"
done
```

Selecciona la ruta correspondiente al paquete que vas a medir. Comprueba que puedes leer el contador y su rango.

```bash
export ENERGY_PATH=/sys/class/powercap/intel-rapl:0/energy_uj
cat "$(dirname "$ENERGY_PATH")/name"
cat "$ENERGY_PATH"
cat "$(dirname "$ENERGY_PATH")/max_energy_range_uj"
```

Si la lista está vacía, verifica que el sistema exponga RAPL. Algunas máquinas virtuales y entornos WSL carecen de estos archivos. Si aparece `Permission denied`, solicita acceso de lectura a la zona. Los experimentos se pueden ejecutar [sin medir energía](uso.md).

## 2. Medir

Este ejemplo ejecuta cinco veces cada variante de suma entera. Genera diez filas de datos.

```bash
ITER=5 OUTPUT_FILE=resultados/local/suma.csv \
  bash scripts/rapl_energia.sh experimentos/aritmetica/suma/sum_int_*.jl

head resultados/local/suma.csv
```

Para medir los doce programas aritméticos en una sola serie, usa el patrón de rutas completo.

```bash
ITER=10 bash scripts/rapl_energia.sh experimentos/aritmetica/*/*.jl
```

| Variable | Valor predeterminado | Uso |
| --- | --- | --- |
| `ITER` | `5` | Repeticiones por programa. Debe ser un entero positivo. |
| `ENERGY_PATH` | `/sys/class/powercap/intel-rapl:0/energy_uj` | Contador elegido en el paso 1. |
| `OUTPUT_FILE` | `resultados/local/energia_AAAAMMDD_HHMMSS.csv` | Archivo nuevo para la serie. Si ya existe, elige otro nombre. |

El script acepta programas `.jl`, `.py` y `.cpp`. Para los dos últimos requiere `python3` y `g++`, respectivamente. La compilación de C++ se hace antes de medir. Si una ejecución falla, el script se detiene y conserva las filas completadas.

## 3. Leer el CSV

Cada fila corresponde a una ejecución completa. El separador de campos es la coma y el separador decimal es el punto.

```csv
timestamp,script,iteracion,tiempo_s,energia_j
```

- `timestamp` registra el final de la ejecución con la zona horaria.
- `script` identifica el archivo y `iteracion` cuenta las repeticiones desde 1.
- `tiempo_s` es el tiempo transcurrido en segundos.
- `energia_j` es la diferencia entre las lecturas de `energy_uj`, dividida por 1 000 000 para convertir microjulios en julios.

Si la lectura final es menor que la inicial, el script suma `max_energy_range_uj` a la diferencia. Dos lecturas solo permiten corregir una vuelta detectable del contador. Usa ejecuciones que consuman menos energía que el rango completo.

## 4. Calcular los promedios

El [programa de análisis](../analisis/resumir.py) usa la biblioteca estándar de Python 3. Muestra el número de ejecuciones, el tiempo medio y la energía media de cada programa. Incluye todas las filas del archivo.

```bash
python3 analisis/resumir.py resultados/local/suma.csv
```

Para comparar resultados, mantén la misma zona y carga de fondo. Registra el modelo del procesador, las versiones de Linux y Julia, los hilos de BLAS y el número de repeticiones. En LU registra además el dispositivo usado.

Consulta la [documentación de powercap del kernel de Linux](https://docs.kernel.org/power/powercap/powercap.html) para identificar zonas, subzonas y unidades.
