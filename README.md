<div align="center">

# Qwen4-35B-A3B · RTX 5090 Laptop 24GB

**本地实测 / Local benchmark · GGUF · llama.cpp · OpenAI-compatible API**

[![auto language](https://img.shields.io/badge/auto%20language-zh%2Fen-0969da)](https://lifeidle.github.io/qwen4-35b-a3b-5090-laptop-24gb/) [![license](https://img.shields.io/badge/model-Apache--2.0-green)](https://huggingface.co/Qwen/Qwen4-35B-A3B) [![GPU](https://img.shields.io/badge/GPU-RTX%205090%20Laptop%2024GB-orange)](docs/quantization.md)

</div>

## 关键数据 / Key facts (at a glance)

| 项目 / Item | 结果 / Result |
|---|---|
| **硬件 / Hardware** | RTX 5090 **Laptop 24GB** + 63.4 GiB RAM |
| **不换模型最快 / Fastest without changing weights** | **Strata 0.2.29 + UD-IQ4_XS**：代码 **265 tok/s**，30K prefill **5,926 tok/s** |
| **总体最快 / Fastest overall** | **Basalt 0.7.2 + NVFP4**：代码 **344 tok/s**，16K prefill **15,736 tok/s** |
| **稳定基线 / Stable baseline** | **llama.cpp b12973 + UD-IQ4_XS**：代码 **157 tok/s**，30K prefill **3,766 tok/s** |
| **原创量化推荐 / Best GGUF quant** | **UD-IQ4_XS**：20.5 GB 权重，95.2% 评测精度，接近 BF16 的 95.3% |
| **Magnitude NVFP4** | 本机实测代码最高 **137 tok/s**，未达到官方估算；不推荐本机使用 |
| **显存 / VRAM** | llama.cpp **20,960 MiB (85.7%)**；Strata **~22.0 GB**；Basalt **~22.2 GB** |
| **最佳 API / APIs** | llama.cpp `:8082/v1` · Strata `:8080/v1` · Basalt `:8080/v1` · Magnitude `:10100/inference/v1` |

> **2026-12-09 更新**：原始结论是 llama.cpp；随后在同一台机器上实测了最新版 Strata、Basalt 0.7.2 NVFP4 与 Magnitude 0.3.23 NVFP4。完整对比见 [docs/engine-benchmarks.md](docs/engine-benchmarks.md)。
>
> **2026-12-10 矩阵更新**：Basalt NVFP4 已跑完 **8 并发 × 9 spec = 72 组**，每组 5 轮。**8 并发 / DFlash2 spec 6** 聚合 **829.5 tok/s**；单请求 **spec 8** 聚合 **374.4 tok/s**。**1M 上下文实测通过**。详见 [docs/basalt-matrix.md](docs/basalt-matrix.md)。

> **语言 / Language**: [自动按浏览器语言切换 / auto-detect by browser language](https://lifeidle.github.io/qwen4-35b-a3b-5090-laptop-24gb/) · [中文完整版](README.zh-CN.md) · [Full English version](README.en.md)
>
> GitHub 的 README 是静态文件，无法真正读取浏览器语言；上面的 Pages 首页用 `navigator.language` 自动选择中文或英文。

---

## 2026-12-09 引擎横评 / Engine benchmark update

**结论：不换模型选 Strata；愿意换 NVFP4 包则选 Basalt。**  
**Takeaway: keep UD-IQ4_XS → Strata; switch to NVFP4 → Basalt.**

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

**质量口径不同，不能把任务准确率和 token 一致率直接比较。**  
**Quality metrics come from different suites — do not compare the percentages directly.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-quality-evidence.svg">
  <img src="assets/charts/engine-quality-evidence.svg" alt="Quality evidence by quantization">
</picture>

---

## 原始基线图表 / Original baseline charts

**提示词越长，处理速度稳定在 3.4k–4.0k tok/s。**  
**Prefill stays at 3.4k–4.0k tok/s from 2K to 30K tokens.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/prefill-by-length.svg">
  <img src="assets/charts/prefill-by-length.svg" alt="Prefill scaling">
</picture>

**解码速度：代码/推理任务 133–157 tok/s，短句因输出太短而偏低。**  
**Decode: 133–157 tok/s on code/reasoning; short chat is lower because it emits very few tokens.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/decode-by-scenario.svg">
  <img src="assets/charts/decode-by-scenario.svg" alt="Decode by scenario">
</picture>

**量化选择：UD-IQ4_XS 在 20.5GB 权重下拿到 95.2% 精度，接近 BF16 的 95.3%。**  
**Quant choice: UD-IQ4_XS hits 95.2% at 20.5GB of weights, nearly BF16's 95.3%.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/quant-accuracy-vram.svg">
  <img src="assets/charts/quant-accuracy-vram.svg" alt="Quant accuracy vs VRAM">
</picture>

**与公开数据对比（硬件和测量方法不同，仅供参考）。**  
**Comparison with public numbers (different hardware/methods — indicative only).**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/public-benchmark-comparison.svg">
  <img src="assets/charts/public-benchmark-comparison.svg" alt="Public benchmark comparison">
</picture>

**MTP 推测解码带来 +22.5% 提升。** **MTP speculative decoding: +22.5%.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/mtp-on-off.svg">
  <img src="assets/charts/mtp-on-off.svg" alt="MTP on/off">
</picture>

**并发提升总吞吐，但单请求变慢。** **Batching raises aggregate throughput but slows each request.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/concurrency.svg">
  <img src="assets/charts/concurrency.svg" alt="Concurrency">
</picture>

**显存分配。** **VRAM budget.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/vram-budget.svg">
  <img src="assets/charts/vram-budget.svg" alt="VRAM budget">
</picture>

**最初的引擎尝试（历史记录）；最新结论见上方横评图。**  
**Initial engine trial (history); see the update above for the current recommendation.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-decision.svg">
  <img src="assets/charts/engine-decision.svg" alt="Engine decision">
</picture>

---

## 中文速览 / Quick look (EN)

**中文**：24GB 笔记本 5090 跑 Qwen4 的核心一直是把 20B 的 engram/PLE 查表留在内存。最初我们用官方 llama.cpp b12973 + UD-IQ4_XS 跑通：显存 20.96GiB、代码 157 tok/s。2026-12-09 同机横评后结论更新：**继续用 UD-IQ4_XS 就选 Strata 0.2.29**（代码 265 tok/s，且不用换量化）；**愿意换 NVFP4 包就选 Basalt 0.7.2**（代码 344 tok/s、16K prefill 15.7k tok/s）。Magnitude 0.3.23 能吃本地 NVFP4，但实测只有 137 tok/s，远低于其官网估算。

**EN**: The trick on a 24GB laptop 5090 is to keep the 20B engram/PLE lookup table in host RAM. The original working setup was llama.cpp b12973 + UD-IQ4_XS: 20.96GiB VRAM, 157 tok/s on code. The 2026-12-09 cross-engine update is clear: **stay on UD-IQ4_XS → Strata 0.2.29** (265 tok/s, no weight change); **switch to NVFP4 → Basalt 0.7.2** (344 tok/s code, 15.7k tok/s 16K prefill). Magnitude 0.3.23 loads the local NVFP4 pack but measured only 137 tok/s, far below its published estimate.

---

## 文档 / Full documents

- [中文完整版 README](README.zh-CN.md) — 选型、参数、全部成绩、局限
- [Full English README](README.en.md) — selection, flags, all results, caveats
- [量化选型细节](docs/quantization.md) / [Quantization details](docs/quantization.md)
- [引擎选型细节](docs/engine-selection.md) / [Engine selection details](docs/engine-selection.md)
- [基准方法与原始数据](docs/benchmarks.md) / [Benchmark methodology](docs/benchmarks.md)
- [2026-12-09 引擎横评：llama.cpp / Strata / Basalt / Magnitude](docs/engine-benchmarks.md)
- [2026-12-10 Basalt NVFP4 并发 × spec 全矩阵 + 1M 上下文](docs/basalt-matrix.md)
- [常见问题 FAQ（中英双语）](docs/faq.md)
- [一键启动脚本](scripts/start-qwen4-24g.bat) · [测试脚本](benchmarks/run_bench.py) · [原始数据](benchmarks/results.json)

## 搜索关键词 / Search phrases

方便通过 GitHub 搜索或搜索引擎找到本仓库的常见查询：

- `Qwen4-35B-A3B 24GB 显存 本地部署`
- `Qwen4 UD-IQ4_XS llama.cpp 速度 测试`
- `Qwen4-35B-A3B GGUF RTX 5090 tokens per second`
- `Qwen4 UD-IQ4_XS vs UD-Q4_K_XL 精度 对比`
- `Qwen4 engram PLE 显存优化`
- `llama-server draft-mtp speculative decoding benchmark`
- `Qwen4 OpenAI API 本地部署`
- `24GB VRAM local LLM Qwen4 benchmark`
- `Qwen4 Strata 0.2.29 UD-IQ4_XS benchmark`
- `Qwen4 Basalt NVFP4 5090 Laptop tok/s`
- `Qwen4 Magnitude NVFP4 benchmark`
- `Qwen4 llama.cpp vs Strata vs Basalt`

## 复现 / Reproduce

双击 `scripts/start-qwen4-24g.bat`，打开 `http://127.0.0.1:8082`，或运行 `python benchmarks/run_bench.py` 重新测试。

Double-click `scripts/start-qwen4-24g.bat`, open `http://127.0.0.1:8082`, or run `python benchmarks/run_bench.py` to reproduce the measurements.
