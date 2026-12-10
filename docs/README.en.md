<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/hero-summary.svg">
  <img src="assets/charts/hero-summary.svg" alt="Qwen4 on RTX 5090 Laptop 24GB — fastest measured aggregate decode: 829.5 tok/s">
</picture>

# Qwen4-35B-A3B on RTX 5090 Laptop 24GB — local deployment & measurements

[Auto language page](https://lifeidle.github.io/qwen4-35b-a3b-5090-laptop-24gb/) · [中文完整版](README.zh-CN.md) · [Repository home](https://github.com/lifeidle/qwen4-35b-a3b-5090-laptop-24gb)

## Key facts (at a glance)

| Item | Result |
|---|---|
| **Hardware** | RTX 5090 **Laptop 24GB** (24,463 MiB) + 63.4 GiB RAM |
| **Fastest without changing weights** | **Strata 0.2.29 + UD-IQ4_XS**: **265 tok/s** code, **5,926 tok/s** 30K prefill |
| **Fastest overall** | **Basalt 0.7.2 + NVFP4**: **344 tok/s** code, **15,736 tok/s** 16K prefill |
| **Stable baseline** | **llama.cpp b12973 + UD-IQ4_XS**: **157 tok/s** code, **3,766 tok/s** 30K prefill |
| **Best GGUF quant** | **UD-IQ4_XS**: 20.5 GB weights, 95.2% eval accuracy vs 95.3% BF16 |
| **Magnitude NVFP4** | **137 tok/s** best code result on this laptop; below its published estimate |
| **VRAM** | llama.cpp **20,960 MiB (85.7%)**; Strata **~22.0 GB**; Basalt **~22.2 GB** |
| **APIs** | llama.cpp `:8082/v1` · Strata `:8080/v1` · Basalt `:8080/v1` · Magnitude `:10100/inference/v1` |

> **2026-12-09 update**: the original conclusion was llama.cpp. We then benchmarked current Strata, Basalt 0.7.2 NVFP4 and Magnitude 0.3.23 NVFP4 on the same machine. See [docs/engine-benchmarks.md](engine-benchmarks.md).
>
> **2026-12-10 matrix update**: Basalt NVFP4 completed an **8 concurrency × 9 spec = 72 combination** matrix, five rounds each. **8 concurrent requests / DFlash2 spec 6 reached 829.5 tok/s aggregate**; single request **spec 8 reached 374.4 tok/s**. **1M context passed**. See [docs/basalt-matrix.md](basalt-matrix.md).

---

## 2026-12-09 engine benchmark update

**Stay on UD-IQ4_XS → Strata. Switch to NVFP4 → Basalt.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-ranking.svg">
  <img src="assets/charts/engine-ranking.svg" alt="Final engine recommendation">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-decode-comparison.svg">
  <img src="assets/charts/engine-decode-comparison.svg" alt="Decode comparison across engines">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-prefill-comparison.svg">
  <img src="assets/charts/engine-prefill-comparison.svg" alt="Prefill comparison across engines">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-concurrency-comparison.svg">
  <img src="assets/charts/engine-concurrency-comparison.svg" alt="Concurrency comparison across engines">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-pack-vram.svg">
  <img src="assets/charts/engine-pack-vram.svg" alt="Model packs and VRAM footprint">
</picture>

**Quality metrics come from different suites — do not compare the percentages directly.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-quality-evidence.svg">
  <img src="assets/charts/engine-quality-evidence.svg" alt="Quality evidence by quantization">
</picture>

---

## Baseline charts (original llama.cpp run)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/prefill-by-length.svg">
  <img src="assets/charts/prefill-by-length.svg" alt="Prefill scaling">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/decode-by-scenario.svg">
  <img src="assets/charts/decode-by-scenario.svg" alt="Decode by scenario">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/quant-accuracy-vram.svg">
  <img src="assets/charts/quant-accuracy-vram.svg" alt="Quant accuracy vs VRAM">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/public-benchmark-comparison.svg">
  <img src="assets/charts/public-benchmark-comparison.svg" alt="Public benchmark comparison">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/mtp-on-off.svg">
  <img src="assets/charts/mtp-on-off.svg" alt="MTP on/off">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/concurrency.svg">
  <img src="assets/charts/concurrency.svg" alt="Concurrency">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/vram-budget.svg">
  <img src="assets/charts/vram-budget.svg" alt="VRAM budget">
</picture>

Initial engine trial (history):

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-decision.svg">
  <img src="assets/charts/engine-decision.svg" alt="Initial engine decision">
</picture>

---

## 1. Environment & model

```text
GPU   NVIDIA GeForce RTX 5090 Laptop, 24,463 MiB, driver 617.42, CUDA UMD 13.4
RAM   63.4 GiB
OS    Windows 11 x64
Model D:\models\Qwen4-35B-A3B-GGUF\UD-IQ4_XS\
      00001-of-00002.gguf (20 GiB) + 00002-of-00002.gguf (11 GiB)
```

Parsed GGUF header: `general.architecture = qwen4exp`, 911 tensors, 41 blocks, 256 experts / 8 routed, `nextn_predict_layers = 1` (the MTP drafter is packed into shard 1), native context 1,048,576, PLE/engram table in shard 2.

Qwen4-35B-A3B is more than "35B": besides 35B MoE weights (3B active per token) it carries a **~20B n-gram lookup table (engram/PLE)** and a **~2B MTP draft head**. Each token reads only 16 engram rows, so the table can stay in host RAM or on SSD — that is how a 24GB card can run it.

## 2. Why `UD-IQ4_XS`

| Quant | Download | Weights with engram offloaded | Unsloth eval accuracy | Fits 24 GB |
|---|---:|---:|---:|---|
| UD-IQ3_XXS | 28.7 GB | 17.2 GB | 94.8% | yes, lower quality |
| **UD-IQ4_XS** | **32.0 GB** | **20.5 GB** | **95.2%** | **yes — chosen** |
| UD-Q4_K_XL | 36.2 GB | 24.7 GB | 95.0% | too tight |
| UD-Q6_K / Q8_K_XL | 51–62 GB | 29–40 GB | 95.3% / 94.8% | no |

(Unsloth's 300-question internal eval; BF16 = 95.3%; differences within ~1 point are noise.)

1. It is the quant Unsloth officially recommends for 24GB devices (RTX 4090 / 5090 laptop class). Measured 20.96 GiB matches the ~20.5 GB estimate.
2. Nearly no quality loss: 95.2% vs BF16 95.3%; also the smallest quant Unsloth recommends for image input.
3. The engram is separable: shard 2 is the PLE table; `-ot per_layer_token_embd=CPU --lazy-mode on` keeps it in host RAM and reads rows on demand.
4. The MTP head is packed into shard 1, so no separate drafter download is needed.

## 3. Engine selection — 2026-12-09 final result

| Goal | Winner | Measured result |
|---|---|---|
| **Keep the existing UD-IQ4_XS weights** | **Strata 0.2.29** | 265 tok/s code; 5,926 tok/s 30K prefill; 191 tok/s aggregate at c=4 |
| **Maximum speed, willing to switch pack** | **Basalt 0.7.2 NVFP4** | 344 tok/s code; 15,736 tok/s 16K prefill; 326 tok/s aggregate at c=4 |
| **Simple, stable, broadly compatible** | **llama.cpp b12973 UD-IQ4_XS** | 157 tok/s code; 3,766 tok/s 30K prefill; OpenAI API works out of the box |
| **Not recommended on this laptop** | Magnitude 0.3.23 NVFP4 | 137 tok/s best code result; 1,782 tok/s 30K prefill; estimate ~192 tok/s was not reached |

The original 2026-12-04 trial used old Strata 0.1.55 and old Basalt 0.3.3: Strata rejected dynamic quant expert geometry and the Basalt Windows archive lacked the converter. Those findings are now historical. Strata 0.2.26+ officially supports Qwen4 and can load the original GGUF directory directly; Basalt 0.7.x ships self-contained NVFP4 packs. See [engine benchmarks](engine-benchmarks.md) and [engine history](engine-selection.md).

## 4. Quick start

Double-click `scripts/start-qwen4-24g.bat`, then open `http://127.0.0.1:8082`. API base URL: `http://127.0.0.1:8082/v1`.

```bat
llama-server.exe ^
  -m "D:\models\Qwen4-35B-A3B-GGUF\UD-IQ4_XS\Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf" ^
  -ngl 999 -fa on --jinja -c 32768 ^
  --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU ^
  --cache-type-k q8_0 --cache-type-v q8_0 ^
  --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 ^
  --spec-type draft-mtp --spec-draft-n-max 1 ^
  --host 127.0.0.1 --port 8082
```

| Flag | Purpose |
|---|---|
| `-ngl 999` | Offload all 40 layers + MTP layer to VRAM |
| `-fa on` | Flash attention, less KV scratch memory |
| `--jinja` | Use the GGUF's embedded chat template (thinking aware) |
| `-c 32768` | 32K context; native 1M is impractical on 24GB |
| `--load-mode mmap --lazy-mode on` | Do not eagerly materialize the engram table |
| `-ot per_layer_token_embd=CPU` | Keep the ~11.5GB PLE/engram tensor in host RAM |
| `--cache-type-k/q8_0` | 8-bit KV cache: half the VRAM, negligible quality loss |
| `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0` | Qwen4 official thinking-mode sampling |
| `--spec-type draft-mtp --spec-draft-n-max 1` | Use the embedded 2B MTP head; depth 1 is conservative |
| `--host 127.0.0.1` | Local-only server, no API key needed |

## 5. Measurements

Numbers come from llama-server's `timings`; one run per scenario, expect ±5–10%. Raw data: `benchmarks/results.json`.

### Short chat

| Scenario | Prompt tok | Completion tok | Prompt tok/s | Decode tok/s | Wall |
|---|---:|---:|---:|---:|---:|
| Cold first request | 38 | 99 | 126.6 | 89.8 | 1.43 s |
| Warm, 26-token prefix cached | 30 | 31 | 50.6 | 84.2 | 0.50 s |

### Prompt-length scaling

| Prompt tokens | Prompt tok/s | Completion tok | Decode tok/s | Wall |
|---:|---:|---:|---:|---:|
| 2,127 | 3,390.8 | 127 | 112.9 | 1.81 s |
| 8,275 | 4,032.7 | 14 | 79.5 | 2.29 s |
| 16,438 | 4,008.7 | 128 | 90.9 | 5.62 s |
| 30,059 | 3,765.7 | 128 | 96.3 | 9.55 s |

### Reasoning effort (same code question)

| `reasoning_effort` | Completion tok | Decode tok/s | Wall | Observation |
|---|---:|---:|---:|---|
| `off` | 345 | 133.4 | 2.88 s | Direct answer |
| `low` | 398 | 148.6 | 2.89 s | Short internal reasoning |
| `high` | 611 | 157.3 | 4.05 s | Longer reasoning, 6k±1 optimized code |

Send `reasoning_effort` as a **top-level** field to avoid the "Conflicting thinking settings" HTTP 500 described in Unsloth's guide.

### Concurrency

| Requests | Total output tok | Aggregate tok/s | Per-request tok/s | Wall |
|---:|---:|---:|---|---:|
| 1 | 158 | 122.7 | 139.6 | 1.29 s |
| 2 | 283 | 146.5 | 99.0 / 90.6 | 1.93 s |
| 4 | 444 | 156.3 | 57.4 / 30.7 / 65.4 / 67.5 | 2.84 s |

### MTP on vs off

| Scenario | MTP on (depth 1) | MTP off | Gain |
|---|---:|---:|---:|
| Code task, `reasoning_low` | **148.6 tok/s** | 121.3 tok/s | **+22.5%** |
| Very short Chinese sentence | 84.2 tok/s | 94.5 tok/s | noisy (31–92 output tokens) |

Draft acceptance was 193/204 (~95%). With `--spec-type none`, llama.cpp logs unused `blk.40.*` warnings — expected, because that block is the MTP draft layer.

### VRAM

Steady at **20,960 MiB / 24,463 MiB (85.7%)** across all scenarios, leaving ~3.4 GiB headroom.

## 6. Quality observations

- Chinese chat, bilingual explanation and code generation were coherent and correct. `judge_prime` used 6k±1 trial division and correctly reported O(√n) / O(1).
- `reasoning_effort` works: `off` answers immediately, `low`/`high` emit a `<think>` block, `high` produced the best implementation.
- A 30K-token technical prompt was answered correctly with no repetition or context loss.
- Vision not tested: `mmproj-BF16.gguf` is absent. UD-IQ4_XS is the minimum quant Unsloth recommends for image input, so adding the projector later is viable.

## 7. Caveats

1. Only 30K tokens were tested; native 1M context cannot fit a full KV cache on 24GB.
2. Single runs, `n_threads=24`, ±5–10% variance.
3. No API key and bound to 127.0.0.1 — do not expose publicly without authentication.
4. MTP depth 2 may be faster but was not tested to preserve VRAM headroom.
5. Accuracy figures are Unsloth's published eval, not local perplexity/GSM8K tests.

## 8. Files

```text
README.md                    bilingual landing page (key facts + charts)
README.zh-CN.md              full Chinese README
README.en.md                 this file
docs/quantization.md         why this quant
docs/engine-selection.md     engine trials and exact errors
docs/benchmarks.md           llama.cpp methodology and raw data
docs/engine-benchmarks.md    2026-12-09 four-engine cross-benchmark
docs/basalt-matrix.md        2026-12-10 concurrency x spec matrix and 1M context
docs/faq.md                  FAQ (bilingual)
assets/charts/*.svg          19 comparison charts (light/dark themes)
tools/generate_charts.py     chart generator
benchmarks/run_bench.py      reproducible benchmark script
benchmarks/basalt_matrix.py  Basalt matrix harness
benchmarks/results.json      raw llama.cpp measurements
benchmarks/results-strata-iq4xs.json
benchmarks/results-basalt-nvfp4.json
benchmarks/results-magnitude-nvfp4.json
benchmarks/basalt-matrix.json / .csv / -rounds.csv
benchmarks/basalt-mtp-reference.json
benchmarks/basalt-long-context.json
scripts/start-qwen4-24g.bat  one-click launcher
```

## 9. Credits

- Model: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (Apache-2.0), [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- Runtime: [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) b12973
- Official guide: [Unsloth — Qwen4 35B-A3B: How to Run Locally](https://unsloth.ai/docs/models/qwen4)

## 10. Search phrases

- `Qwen4-35B-A3B 24GB VRAM local deployment`
- `Qwen4 UD-IQ4_XS llama.cpp benchmark`
- `Qwen4 GGUF RTX 5090 tokens per second`
- `UD-IQ4_XS vs UD-Q4_K_XL accuracy`
- `Qwen4 engram PLE VRAM optimization`
- `llama-server draft-mtp speculative decoding benchmark`
- `Qwen4 OpenAI-compatible API local`
- `Qwen4 Strata 0.2.29 UD-IQ4_XS benchmark`
- `Qwen4 Basalt NVFP4 5090 Laptop tok/s`
- `Qwen4 Magnitude NVFP4 benchmark`
- `Qwen4 llama.cpp vs Strata vs Basalt`
