<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/charts/dark/hero-summary.svg">
  <img src="docs/assets/charts/hero-summary.svg" alt="Qwen4 on RTX 5090 Laptop 24GB — fastest measured aggregate decode: 829.5 tok/s">
</picture>

# Qwen4-35B-A3B on RTX 5090 Laptop 24GB

Local deployment and multi-engine benchmarks. The current fastest result is **Basalt 0.7.2 + NVFP4 + DFlash2 spec 6 + 8 concurrent requests**.

| Metric | Result |
|---|---:|
| **Fastest aggregate decode** | **829.5 tok/s** (median of 5 rounds, range 719.3–844.3) |
| Single request, aggregate | **374.4 tok/s** (DFlash2 spec 8) |
| Single request, engine decode | **440.9 tok/s** (DFlash2 spec 7) |
| Configuration matrix | Concurrency 1–8 × spec 0–8, **72 combinations**, 5 rounds each |
| Long context | **1,048,446 tokens** passed; TTFT 117.6 s, decode 113.9 tok/s |
| Best without changing weights | **Strata 0.2.29 + UD-IQ4_XS**, 265 tok/s on code |
| VRAM | 24,463 MiB total; 22,332 MiB peak at the fastest config |

## TL;DR

- **Maximum speed**: Basalt NVFP4, 8 concurrent requests + DFlash2 spec 6, **829.5 tok/s**
- **Keep existing weights**: Strata 0.2.29 loads the existing UD-IQ4_XS GGUF directly, **265 tok/s** on code
- **Most stable**: Basalt NVFP4, 6 concurrent requests + spec 7, **733.5 tok/s**, CV 1.37%
- **MTP reference**: slower than DFlash2 — 315.8 tok/s single request, 527.0 tok/s at c=8
- **Quality**: UD-IQ4_XS is the safe 24GB GGUF default; NVFP4 is faster but has a different fidelity profile

## Documentation

- [完整中文首页](docs/README.zh-CN.md)
- [Basalt concurrency × spec matrix + 1M context](docs/basalt-matrix.md)
- [Four-engine comparison: llama.cpp / Strata / Basalt / Magnitude](docs/engine-benchmarks.md)
- [Benchmark methodology](docs/benchmarks.md) · [Quantization](docs/quantization.md) · [Engine history](docs/engine-selection.md) · [FAQ](docs/faq.md)

## Raw data

- [Basalt matrix JSON](docs/benchmarks/basalt-matrix.json) · [CSV](docs/benchmarks/basalt-matrix.csv) · [per-round data](docs/benchmarks/basalt-matrix-rounds.csv)
- [MTP reference](docs/benchmarks/basalt-mtp-reference.json) · [long context](docs/benchmarks/basalt-long-context.json)
- [Four-engine raw data directory](docs/benchmarks/): Strata / Basalt / Magnitude / llama.cpp

Live page: https://lifeidle.github.io/qwen4-35b-a3b-5090-laptop-24gb/
