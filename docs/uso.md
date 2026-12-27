# Ejecutar los experimentos

Instala [Julia](https://julialang.org/downloads/) y abre una terminal en la raíz del repositorio. Los ejemplos de CPU se probaron con Julia 1.10.10. RAPL solo se necesita para [medir energía](rapl.md).

```bash
julia --version
julia experimentos/aritmetica/suma/sum_int_64.jl
```

La última línea de la suma con `Int64` debe mostrar `Resultado acumulado (acc) = 114693500000000`.

## Aritmética

Cada programa recorre un millón de veces los 361 pares ordenados de un conjunto de 19 valores. Imprime el resultado acumulado.

| Operación | Enteros | Punto flotante |
| --- | --- | --- |
| [Suma](../experimentos/aritmetica/suma/) | `sum_int_32.jl`, `sum_int_64.jl` | `sum_flot_32.jl`, `sum_flot_64.jl` |
| [Multiplicación](../experimentos/aritmetica/multiplicacion/) | `mul_int_32.jl`, `mul_int_64.jl` | `mul_flot_32.jl`, `mul_flot_64.jl` |
| [División](../experimentos/aritmetica/division/) | `div_int_32.jl`, `div_int_64.jl` | `div_flot_32.jl`, `div_flot_64.jl` |

Para ejecutar los doce programas desde Bash, usa el siguiente bucle.

```bash
for programa in experimentos/aritmetica/*/*.jl; do
    julia "$programa"
done
```

La división entera usa `÷` y la de punto flotante usa `/`. Los acumuladores de `Int32` pueden desbordarse y los de `Float32` acumulan errores de redondeo. Por eso los valores impresos pueden diferir entre variantes.

## Números primos

Los [cuatro programas](../experimentos/primos/) generan un millón de primos. Los dos primeros usan el resto de la división entera. Los otros dos comparan el cociente con el entero más cercano. El último primo obtenido en las cuatro pruebas fue 15 485 863.

```bash
julia experimentos/primos/Precision_simple.jl
julia experimentos/primos/Precision_doble.jl
julia experimentos/primos/Flotantes_precision_simple.jl
julia experimentos/primos/Flotantes_precision_doble.jl
```

## Factorización LU

Los [programas de LU](../experimentos/lu/) construyen una matriz tridiagonal de 10 000 × 10 000 almacenada como matriz densa y resuelven un sistema cuya solución es un vector de unos. Reservan varias copias de la matriz. Cada copia ocupa unos 400 MB en `Float32` u 800 MB en `Float64`.

Las variantes de 64 bits y precisión mixta se ejecutan en CPU.

```bash
julia experimentos/lu/64_Frank_lu.jl
julia experimentos/lu/32_64_Frank_lur_refinado.jl
```

La variante mixta factoriza en `Float32` y calcula el residuo en `Float64`. Se detiene cuando el error relativo es menor que `1e-14` o tras 20 iteraciones. El programa también hace una factorización inicial antes de llamar a la función de refinamiento. Las mediciones del programa completo incluyen ambas factorizaciones.

La variante de 32 bits usa una GPU NVIDIA y [CUDA.jl](https://cuda.juliagpu.org/stable/installation/overview/). Instala el paquete una vez en el entorno de Julia que vas a usar.

```bash
julia -e 'using Pkg; Pkg.add("CUDA")'
julia -e 'using CUDA; @assert CUDA.functional()'
julia experimentos/lu/32_Frank_lu.jl
```

Cada programa reemplaza su propio archivo en `resultados/local/lu/`.

| Variante | Archivo |
| --- | --- |
| `Float64` | `result64.csv` |
| Mixta | `refinamiento32.csv` |
| `Float32` | `result32.csv` |

`forward_error` mide el error relativo de la solución y `backward_error` el residuo normalizado. La columna `cond` vale cero porque el código omite el cálculo del número de condición.

## Tiempo y energía

Sigue la [guía de RAPL](rapl.md) para generar un CSV con una fila por ejecución. Para ver las mediciones anteriores, consulta los [resultados históricos](../resultados/README.md).
