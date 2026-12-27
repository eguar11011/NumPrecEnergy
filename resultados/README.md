# Historical results

The [summary CSV](resumen.csv) lists 17 programs, their numeric types, mean execution times, mean energy use, and source commits. The [main tables and charts](../README.md#results) show these means rounded to four decimal places.

The original notebooks preserve summary statistics and figures. The raw measurements are unavailable, so the means cannot be recalculated from individual runs. Where shown, ± and the error bars represent one standard deviation.

## Arithmetic

At each bit width, integer operations used less energy than their floating-point counterparts. Floating-point division finished sooner. Integer division discards the fractional part of the quotient.

| Operation | Type | Time (s) | Energy (J) |
| --- | --- | ---: | ---: |
| Division | Float32 | 0.5809 ± 0.0193 | 5.8115 ± 0.2650 |
| Division | Int32 | 0.6746 ± 0.0015 | 4.7985 ± 0.1829 |
| Division | Float64 | 0.6192 ± 0.0042 | 5.8894 ± 0.1634 |
| Division | Int64 | 0.7574 ± 0.0015 | 4.9974 ± 0.1801 |
| Multiplication | Float32 | 0.4180 ± 0.0012 | 4.4367 ± 0.0858 |
| Multiplication | Int32 | 0.2580 ± 0.0031 | 3.9528 ± 0.1749 |
| Multiplication | Float64 | 0.4132 ± 0.0019 | 4.4558 ± 0.3086 |
| Multiplication | Int64 | 0.2596 ± 0.0015 | 3.7273 ± 0.0809 |
| Addition | Float32 | 0.4176 ± 0.0014 | 4.3084 ± 0.1144 |
| Addition | Int32 | 0.2591 ± 0.0018 | 3.8059 ± 0.1296 |
| Addition | Float64 | 0.4125 ± 0.0011 | 4.4091 ± 0.0787 |
| Addition | Int64 | 0.2530 ± 0.0014 | 3.6498 ± 0.0669 |

![Mean energy and standard deviation for division, multiplication, and addition at both bit widths](aritmetica/energy_comparison_2x3.png)

![Mean execution time and standard deviation for division, multiplication, and addition at both bit widths](aritmetica/time_comparison_2x3.png)

Cell 2 of [Visualizacion.ipynb at 22dad2d](https://github.com/eguar11011/NumPrecEnergy/blob/22dad2d5e4a3476a49e4a1142a9e62f32e0c31bc/Visualizacion.ipynb) reports these values to four decimal places. In the original figures, `flot` means floating point and `int` means integer. The current filenames use `flot`, so the notebook’s filename pattern needs to match that spelling.

[Energy by program](aritmetica/energy_consumption_comparison.png) · [Time by program](aritmetica/execution_time_comparison.png)

## Prime generation

### Integer comparison

The main README uses the integer runs from cell 3 of [Visualizacion.ipynb](../analisis/historico/Visualizacion.ipynb). Filtering retained 882 of 958 observations. The summary CSV uses the current filename `Precision_doble.jl` for the notebook’s `Precisión_doble.jl`.

| Type | Mean time (s) | Mean energy (J) |
| --- | ---: | ---: |
| Int32 | 0.960003 | 9.731871 |
| Int64 | 1.077888 | 10.835139 |

![Mean execution time and energy for the integer prime generation runs](primos/integer_prime_means.png)

### Separate comparison of four numeric types

`Float32` had the lowest mean time and energy use in this series. [Resultados.ipynb at eaf9852](https://github.com/eguar11011/NumPrecEnergy/blob/eaf98526063b10aee2ef603e55ab94e14072239d/Resultados.ipynb) preserves the plot without a table of exact means. The summary CSV excludes this series.

![Separate prime generation measurements for Float64, Float32, Int64, and Int32](primos/comparacion_precision.png)

[Download the original PDF](primos/comparacion_precision.pdf)

## LU factorization

[Resultados.ipynb](../analisis/historico/Resultados.ipynb) shows 1,500 observations before filtering. Cell 5 reports the following means and standard deviations.

| Precision | Time (s) | Energy (J) |
| --- | ---: | ---: |
| Float32 | 1.270499 ± 0.006857 | 83.749030 ± 0.557586 |
| Float64 | 1.847449 ± 0.007425 | 126.718533 ± 0.629434 |
| Mixed precision | 2.424487 ± 0.007235 | 160.761757 ± 0.602788 |

![Mean execution time and energy with standard deviations for the three LU variants](lu/comparacion_precision_corregida.png)

The mixed-precision program performs two factorizations and iterative refinement. The current `Float32` implementation uses CUDA. The CPU package counter excludes energy consumed by a dedicated GPU. The notebook does not identify the hardware used for each historical run.

## Data processing

The integer prime and LU analyses excluded values outside `[Q1 − 1.5 × IQR, Q3 + 1.5 × IQR]`, where `IQR = Q3 − Q1`. Both notebooks pooled the variants to calculate quartiles. The prime analysis computed both thresholds from the original data. The LU analysis filtered time first, then recalculated the energy quartiles on the remaining rows.

[Clean_data.ipynb](../analisis/historico/Clean_data.ipynb) repaired older CSVs where decimal commas split measurements into separate fields. The [current RAPL script](../scripts/rapl_energia.sh) uses decimal points and saves new measurements in `resultados/local/`. The [summary script](../analisis/resumir.py) averages all rows without filtering.

## Regenerate the main charts

Run these commands from the repository root with Python 3.9 or later.

```bash
python -m pip install "matplotlib>=3.6"
python analisis/plot_results.py
```

The [plotting script](../analisis/plot_results.py) reads `resultados/resumen.csv` and regenerates the three charts in the main README. It leaves the original figures unchanged.
