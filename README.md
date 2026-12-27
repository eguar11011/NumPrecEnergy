# NumPrecEnergy

NumPrecEnergy compares execution time and energy use across 19 Julia programs. The experiments cover 32-bit and 64-bit arithmetic, prime generation, and LU factorization with single, double, and mixed precision.

## Results

All values are means per run. Time is in seconds and energy is in joules.

### Arithmetic

`Int64` used less energy for addition and multiplication. `Int32` used **4.0% less energy** than `Int64` for division.

`Float32` used less energy for all three operations. `Float64` was faster for addition and multiplication.

| Operation | 32-bit time (s) | 64-bit time (s) | 32-bit energy (J) | 64-bit energy (J) |
| --- | ---: | ---: | ---: | ---: |
| Integer addition | 0.2591 | 0.2530 | 3.8059 | **3.6498** |
| Integer multiplication | 0.2580 | 0.2596 | 3.9528 | **3.7273** |
| Integer division | 0.6746 | 0.7574 | **4.7985** | 4.9974 |
| Float addition | 0.4176 | 0.4125 | **4.3084** | 4.4091 |
| Float multiplication | 0.4180 | 0.4132 | **4.4367** | 4.4558 |
| Float division | 0.5809 | 0.6192 | **5.8115** | 5.8894 |

![Mean execution time and energy for 32-bit and 64-bit integer and floating-point arithmetic](resultados/aritmetica/arithmetic_means.png)

### Prime generation

`Int32` used **10.2% less energy** than `Int64` and finished sooner.

| Type | Mean time (s) | Mean energy (J) |
| --- | ---: | ---: |
| `Int32` | 0.9600 | **9.7319** |
| `Int64` | 1.0779 | 10.8351 |

![Mean time and energy for prime generation with Int32 and Int64](resultados/primos/integer_prime_means.png)

### LU factorization

Mixed precision with iterative refinement took the longest and recorded the highest energy use.

| Precision | Mean time (s) | Mean energy (J) |
| --- | ---: | ---: |
| `Float32` | 1.2705 | 83.7490 |
| `Float64` | 1.8474 | 126.7185 |
| Mixed precision | 2.4245 | 160.7618 |

![Mean time and energy for LU factorization with Float32, Float64, and mixed precision](resultados/lu/lu_means.png)

The current `Float32` implementation runs on a GPU. The other two run on the CPU. The CPU package RAPL counter excludes the dedicated GPU, so these results cannot isolate the effect of precision.

[Data sources and original figures](resultados/README.md) · [Download the means (CSV)](resultados/resumen.csv)

[Run the experiments (Spanish)](docs/uso.md) · [Measure energy with RAPL (Spanish)](docs/rapl.md)

## License

[Apache License 2.0](LICENSE)

## Author’s note

I, Eduards Chipatecua, hope that measuring energy consumption becomes standard practice in every research paper.
