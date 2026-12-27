# Resultados históricos

El [CSV de promedios](resumen.csv) reúne los 17 resultados numéricos de las [tablas principales](../README.md#resultados). Cada fila identifica el programa, el tipo de dato, el tiempo en segundos, la energía en julios y el commit de origen.

Los cuadernos conservan las estadísticas y las figuras. Faltan los CSV con las mediciones individuales que permitirían recalcular los promedios.

## Aritmética

Se compararon doce programas. En las tres operaciones, las variantes enteras consumieron menos energía que las de punto flotante con el mismo número de bits. En división, las variantes de punto flotante terminaron antes. La división entera descarta la parte fraccionaria del cociente.

La segunda celda de [Visualizacion.ipynb en 22dad2d](https://github.com/eguar11011/NumPrecEnergy/blob/22dad2d5e4a3476a49e4a1142a9e62f32e0c31bc/Visualizacion.ipynb) conserva las medias y desviaciones estándar por operación, tipo y número de bits. Se usaron las medias impresas, redondeadas a cuatro decimales. Para repetir el análisis con los nombres actuales, el patrón de tipo debe reconocer `flot` en los nombres de archivo.

![Energía media de los doce programas aritméticos, agrupada por operación y número de bits](aritmetica/energy_comparison_2x3.png)

![Tiempo medio de los doce programas aritméticos, agrupado por operación y número de bits](aritmetica/time_comparison_2x3.png)

También se conservaron las figuras por programa de [energía](aritmetica/energy_consumption_comparison.png) y [tiempo](aritmetica/execution_time_comparison.png).

## Números primos

Hay dos series de mediciones.

**Serie con enteros.** La tabla principal usa la tercera celda de [Visualizacion.ipynb](../analisis/historico/Visualizacion.ipynb). De 958 registros se conservaron 882 después de filtrar los valores atípicos de tiempo y energía. `Int32` consumió en promedio 9,731871 J y `Int64`, 10,835139 J. El CSV identifica el archivo histórico `Precisión_doble.jl` con su nombre actual, `Precision_doble.jl`.

**Serie con cuatro tipos.** `Float32` fue la variante más rápida y la que consumió menos energía. [Resultados.ipynb en eaf9852](https://github.com/eguar11011/NumPrecEnergy/blob/eaf98526063b10aee2ef603e55ab94e14072239d/Resultados.ipynb) conserva la gráfica sin una tabla de medias impresa. Esta serie se presenta por separado y queda fuera del CSV.

![Tiempo y energía medios de la generación de primos con Float64, Float32, Int64 e Int32](primos/comparacion_precision.png)

[Descargar la figura en PDF](primos/comparacion_precision.pdf)

## Factorización LU

[Resultados.ipynb](../analisis/historico/Resultados.ipynb) muestra 1 500 registros antes del filtrado. La quinta celda contiene las medias y las desviaciones estándar de las tres variantes.

La variante mixta registró el mayor tiempo y consumo. El programa incluye dos factorizaciones y el refinamiento iterativo. La versión actual de `Float32` usa CUDA. El contador del paquete de CPU excluye la energía de la GPU dedicada. El cuaderno histórico no identifica el hardware usado en cada ejecución.

![Tiempo y energía medios de LU en 32 bits, 64 bits y precisión mixta](lu/comparacion_precision_corregida.png)

## Tratamiento de los datos

En primos con enteros y LU se descartaron valores fuera del intervalo `[Q1 − 1,5 × RIC, Q3 + 1,5 × RIC]`, donde `RIC = Q3 − Q1`. Cada cuaderno calculó los cuartiles sobre el conjunto de variantes. En primos se usó el conjunto inicial para ambos límites. En LU se filtró primero el tiempo y se recalcularon los cuartiles para la energía.

[Clean_data.ipynb](../analisis/historico/Clean_data.ipynb) reparaba archivos antiguos en los que la coma decimal dividía cada medición en dos campos. Los [CSV nuevos de RAPL](../docs/rapl.md) usan punto decimal y se guardan en `resultados/local/`. El [resumen de nuevas mediciones](../analisis/resumir.py) calcula las medias de todas las filas sin aplicar estos filtros.
