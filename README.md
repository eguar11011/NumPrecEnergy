# NumPrecEnergy

NumPrecEnergy reúne 19 programas de Julia para comparar el tiempo de ejecución y el consumo de energía con datos de 32 y 64 bits. Se evaluaron la suma, la multiplicación, la división, la generación de números primos y la factorización LU.

## Resultados

En suma y multiplicación de enteros, `Int64` consumió menos energía. En división, `Int32` consumió un **4,0 % menos** que `Int64` y en generación de primos, un **10,2 % menos**.

En las tres operaciones de punto flotante, `Float32` consumió menos energía. `Float64` fue más rápido en suma y multiplicación.

| Prueba | Tiempo 32 bits (s) | Tiempo 64 bits (s) | Energía 32 bits (J) | Energía 64 bits (J) |
| --- | ---: | ---: | ---: | ---: |
| Suma de enteros | 0,2591 | 0,2530 | 3,8059 | **3,6498** |
| Multiplicación de enteros | 0,2580 | 0,2596 | 3,9528 | **3,7273** |
| División de enteros | 0,6746 | 0,7574 | **4,7985** | 4,9974 |
| Primos con enteros | 0,9600 | 1,0779 | **9,7319** | 10,8351 |
| Suma en punto flotante | 0,4176 | 0,4125 | **4,3084** | 4,4091 |
| Multiplicación en punto flotante | 0,4180 | 0,4132 | **4,4367** | 4,4558 |
| División en punto flotante | 0,5809 | 0,6192 | **5,8115** | 5,8894 |

Los valores son promedios por ejecución. La negrita indica el menor consumo de cada fila.

### Factorización LU

| Precisión | Tiempo medio (s) | Energía media (J) |
| --- | ---: | ---: |
| `Float32` | 1,2705 | 83,7490 |
| `Float64` | 1,8474 | 126,7185 |
| Mixta con refinamiento | 2,4245 | 160,7618 |

En el código actual, `Float32` usa GPU y las otras dos variantes usan CPU. El contador RAPL del procesador excluye la energía de la GPU dedicada. Los datos históricos no permiten aislar el efecto de la precisión.

[Gráficas y fuentes de los datos](resultados/README.md) · [Promedios en CSV](resultados/resumen.csv) · [Ejecutar los experimentos](docs/uso.md) · [Medir con RAPL](docs/rapl.md)

## Licencia

[Apache License 2.0](LICENSE)

## Nota

Yo, Eduards Chipatecua, espero que la medición de energía sea habitual en todos los papers.
