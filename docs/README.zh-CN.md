<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/hero-summary.svg">
  <img src="assets/charts/hero-summary.svg" alt="Qwen4 RTX 5090 Laptop 24GB 最快实测：829.5 tok/s 聚合解码">
</picture>

# Qwen4-35B-A3B 在 RTX 5090 Laptop 24GB 上的本地部署与实测

[自动语言版 / Auto language](https://lifeidle.github.io/qwen4-35b-a3b-5090-laptop-24gb/) · [English version](README.en.md) · [仓库根首页 / Repository home](https://github.com/lifeidle/qwen4-35b-a3b-5090-laptop-24gb)

## 关键数据（置顶）

| 项目 | 结果 |
|---|---|
| **硬件** | RTX 5090 **Laptop 24GB**（24,463 MiB）+ 63.4 GiB 内存 |
| **不换模型最快** | **Strata 0.2.29 + UD-IQ4_XS**：代码 **265 tok/s**，30K prefill **5,926 tok/s** |
| **总体最快** | **Basalt 0.7.2 + NVFP4**：代码 **344 tok/s**，16K prefill **15,736 tok/s** |
| **稳定基线** | **llama.cpp b12973 + UD-IQ4_XS**：代码 **157 tok/s**，30K prefill **3,766 tok/s** |
| **最佳 GGUF 量化** | **UD-IQ4_XS**：20.5GB 权重，95.2% 评测精度，接近 BF16 的 95.3% |
| **Magnitude NVFP4** | 本机代码最高 **137 tok/s**，未达到官方估算；不推荐本机使用 |
| **显存** | llama.cpp **20,960 MiB（85.7%）**；Strata **约 22.0GB**；Basalt **约 22.2GB** |
| **API** | llama.cpp `:8082/v1` · Strata `:8080/v1` · Basalt `:8080/v1` · Magnitude `:10100/inference/v1` |

> **2026-12-09 更新**：最初结论是 llama.cpp。随后在同一台机器上实测最新版 Strata、Basalt 0.7.2 NVFP4 与 Magnitude 0.3.23 NVFP4，完整对比见 [docs/engine-benchmarks.md](engine-benchmarks.md)。
>
> **2026-12-10 矩阵更新**：Basalt NVFP4 已跑完 **8 并发 × 9 spec = 72 组**，每组 5 轮。**8 并发 / DFlash2 spec 6** 聚合 **829.5 tok/s**；单请求 **spec 8** 聚合 **374.4 tok/s**。**1M 上下文实测通过**。详见 [docs/basalt-matrix.md](basalt-matrix.md)。

---

## 2026-12-09 引擎横评

**结论：不换模型选 Strata；愿意换 NVFP4 包则选 Basalt。**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-ranking.svg">
  <img src="assets/charts/engine-ranking.svg" alt="最终引擎推荐">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-decode-comparison.svg">
  <img src="assets/charts/engine-decode-comparison.svg" alt="各引擎解码速度对比">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-prefill-comparison.svg">
  <img src="assets/charts/engine-prefill-comparison.svg" alt="各引擎提示词处理速度对比">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-concurrency-comparison.svg">
  <img src="assets/charts/engine-concurrency-comparison.svg" alt="各引擎并发吞吐对比">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-pack-vram.svg">
  <img src="assets/charts/engine-pack-vram.svg" alt="模型包与显存占用">
</picture>

**质量口径不同，不能把任务准确率和 token 一致率直接比较。**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-quality-evidence.svg">
  <img src="assets/charts/engine-quality-evidence.svg" alt="不同量化质量证据">
</picture>

---

## 原始基线图表

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/prefill-by-length.svg">
  <img src="assets/charts/prefill-by-length.svg" alt="提示词长度与处理速度">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/decode-by-scenario.svg">
  <img src="assets/charts/decode-by-scenario.svg" alt="各场景解码速度">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/quant-accuracy-vram.svg">
  <img src="assets/charts/quant-accuracy-vram.svg" alt="量化精度与显存对比">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/public-benchmark-comparison.svg">
  <img src="assets/charts/public-benchmark-comparison.svg" alt="与公开数据对比">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/mtp-on-off.svg">
  <img src="assets/charts/mtp-on-off.svg" alt="MTP 开关对比">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/concurrency.svg">
  <img src="assets/charts/concurrency.svg" alt="并发吞吐">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/vram-budget.svg">
  <img src="assets/charts/vram-budget.svg" alt="显存预算">
</picture>

最初的引擎尝试（历史记录）：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/charts/dark/engine-decision.svg">
  <img src="assets/charts/engine-decision.svg" alt="最初的引擎选型">
</picture>

---

## 1. 环境与模型

```text
GPU   NVIDIA GeForce RTX 5090 Laptop，24,463 MiB，驱动 617.42，CUDA UMD 13.4
RAM   63.4 GiB
系统   Windows 11 x64
模型目录 D:\models\Qwen4-35B-A3B-GGUF\UD-IQ4_XS\
        00001-of-00002.gguf (20 GiB) + 00002-of-00002.gguf (11 GiB)
```

GGUF 头解析结果：`general.architecture = qwen4exp`，911 个张量，41 个 block，256 专家 / 每次激活 8 个，`nextn_predict_layers = 1`（MTP 草稿层打包在分片 1），原生上下文 1,048,576，PLE/engram 表在分片 2。

Qwen4-35B-A3B 不只是 35B：除 35B MoE 权重（每 token 激活 3B）外，还有约 **20B 的 n-gram 查表（engram/PLE）** 和约 **2B 的 MTP 草稿头**。engram 每行只有 16 个读取，因此可以留在内存或 SSD，这正是 24GB 显卡能跑的原因。

## 2. 为什么选 UD-IQ4_XS

| 量化 | 下载 | engram 外置后的权重 | Unsloth 评测精度 | 24GB 可行 |
|---|---:|---:|---:|---|
| UD-IQ3_XXS | 28.7 GB | 17.2 GB | 94.8% | 可以，但精度下降 |
| **UD-IQ4_XS** | **32.0 GB** | **20.5 GB** | **95.2%** | **是 — 本次选择** |
| UD-Q4_K_XL | 36.2 GB | 24.7 GB | 95.0% | 太紧张 |
| UD-Q6_K / Q8_K_XL | 51–62 GB | 29–40 GB | 95.3% / 94.8% | 否 |

（Unsloth 300 题内部评测，BF16 参考 95.3%；1 个百分点以内视为噪声。）

理由：

1. 这是 Unsloth 官方针对 24GB 设备（RTX 4090 / 5090 Laptop）推荐的量化档，实测 20.96 GiB 显存与估算的 20.5 GB 吻合。
2. 精度几乎无损：95.2% vs BF16 95.3%；也是官方支持图片输入的最低量化档。
3. engram 可分离：第二个分片就是 PLE 表，用 `-ot per_layer_token_embd=CPU --lazy-mode on` 留在主机内存按需读取。
4. MTP 头打包在分片 1，无需额外下载草稿模型。

## 3. 引擎选型：2026-12-09 最终结论

| 目标 | 赢家 | 实测结果 |
|---|---|---|
| **继续用现有 UD-IQ4_XS 权重** | **Strata 0.2.29** | 代码 265 tok/s，30K prefill 5,926 tok/s，4 并发聚合 191 tok/s |
| **追求最高速度、愿意换包** | **Basalt 0.7.2 NVFP4** | 代码 344 tok/s，16K prefill 15,736 tok/s，4 并发聚合 326 tok/s |
| **简单、稳定、兼容广** | **llama.cpp b12973 UD-IQ4_XS** | 代码 157 tok/s，30K prefill 3,766 tok/s，OpenAI API 开箱可用 |
| **本机不推荐** | Magnitude 0.3.23 NVFP4 | 代码最高 137 tok/s，30K prefill 1,782 tok/s，未达到约 192 tok/s 的估算 |

2026-12-04 最初测试的是 Strata 0.1.55 与 Basalt 0.3.3：当时 Strata 不接受动态量化专家几何，Basalt Windows 包没有转换工具。这些记录现在只作历史参考。Strata 0.2.26+ 已正式支持 Qwen4，并可直接加载原始 GGUF 目录；Basalt 0.7.x 提供自包含 NVFP4 包。详见 [引擎横评](engine-benchmarks.md) 与 [历史记录](engine-selection.md)。

## 4. 快速开始

双击 `scripts/start-qwen4-24g.bat`，然后打开 `http://127.0.0.1:8082`。API 地址 `http://127.0.0.1:8082/v1`。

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

| 参数 | 作用 |
|---|---|
| `-ngl 999` | 全部 40 层 + MTP 层进显存 |
| `-fa on` | Flash Attention，降低 KV 临时显存 |
| `--jinja` | 使用 GGUF 内置 chat template（含 thinking） |
| `-c 32768` | 32K 上下文；1M 原生上下文在 24GB 上不现实 |
| `--load-mode mmap --lazy-mode on` | 不立刻展开巨大的 engram 表 |
| `-ot per_layer_token_embd=CPU` | 约 11.5GB 的 PLE/engram 放内存 |
| `--cache-type-k/q8_0` | 8-bit KV，显存减半、精度损失极小 |
| `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0` | Qwen4 官方思考模式采样参数 |
| `--spec-type draft-mtp --spec-draft-n-max 1` | 使用内置 2B MTP 草稿头，深度 1 保守省显存 |
| `--host 127.0.0.1` | 仅本机监听，无需 API key |

## 5. 实测成绩

数据来自 llama-server 的 `timings`，单次运行，误差约 ±5–10%。原始数据见 `benchmarks/results.json`。

### 短对话

| 场景 | 输入 tok | 输出 tok | 输入 tok/s | 解码 tok/s | 用时 |
|---|---:|---:|---:|---:|---:|
| 冷启动首请求 | 38 | 99 | 126.6 | 89.8 | 1.43 s |
| 热身、前缀命中 26 tok | 30 | 31 | 50.6 | 84.2 | 0.50 s |

### 长提示词处理

| 提示词 tokens | 处理 tok/s | 输出 tok | 解码 tok/s | 用时 |
|---:|---:|---:|---:|---:|
| 2,127 | 3,390.8 | 127 | 112.9 | 1.81 s |
| 8,275 | 4,032.7 | 14 | 79.5 | 2.29 s |
| 16,438 | 4,008.7 | 128 | 90.9 | 5.62 s |
| 30,059 | 3,765.7 | 128 | 96.3 | 9.55 s |

### 思考档位（同一道代码题）

| `reasoning_effort` | 输出 tok | 解码 tok/s | 用时 | 观察 |
|---|---:|---:|---:|---|
| `off` | 345 | 133.4 | 2.88 s | 直接回答 |
| `low` | 398 | 148.6 | 2.89 s | 短推理 |
| `high` | 611 | 157.3 | 4.05 s | 推理更长，代码采用 6k±1 优化 |

注意：`reasoning_effort` 要放在请求顶层，否则可能触发 Unsloth 指南提到的 "Conflicting thinking settings" HTTP 500。

### 并发

| 并发数 | 总输出 tok | 聚合 tok/s | 单请求 tok/s | 用时 |
|---:|---:|---:|---|---:|
| 1 | 158 | 122.7 | 139.6 | 1.29 s |
| 2 | 283 | 146.5 | 99.0 / 90.6 | 1.93 s |
| 4 | 444 | 156.3 | 57.4 / 30.7 / 65.4 / 67.5 | 2.84 s |

### MTP 开关

| 场景 | MTP 开（深度 1） | MTP 关 | 提升 |
|---|---:|---:|---:|
| 代码任务，`reasoning_low` | **148.6 tok/s** | 121.3 tok/s | **+22.5%** |
| 极短中文句 | 84.2 tok/s | 94.5 tok/s | 样本太短，噪声大 |

开启时草稿接受率 193/204（约 95%）。关闭时 llama.cpp 会提示 `blk.40.*` 未使用，这是正常的——那一层就是 MTP 草稿层。

### 显存

各阶段均稳定在 **20,960 MiB / 24,463 MiB（85.7%）**，剩余约 3.4 GiB。

## 6. 质量观察

- 中文对话、中英解释、代码生成均正确；`judge_prime` 使用了 6k±1 试除法并正确给出 O(√n) / O(1)。
- 模型能遵循 `reasoning_effort`：off 直接答，low/high 先输出 `<think>`，high 给出更优实现。
- 30K 长上下文回答正确，无重复或失忆。
- 未测视觉：`mmproj-BF16.gguf` 不在目录中；UD-IQ4_XS 是官方推荐图片输入的最低档，后续可加。

## 7. 局限

1. 只测到 30K，原生 1M 上下文在 24GB 上无法容纳完整 KV。
2. 单次测试，`n_threads=24`，波动约 ±5–10%。
3. 服务未设置 API key 且只监听 127.0.0.1，不要直接暴露到公网。
4. MTP 深度 2 可能更快，但为留显存余量未测试。
5. 精度数字来自 Unsloth 官方评测，不是本地 perplexity/GSM8K 测试。

## 8. 文件

```text
README.md                    双语首页（关键数据 + 图表）
README.zh-CN.md              本文件
README.en.md                 英文完整版
docs/quantization.md         量化选型细节
docs/engine-selection.md     引擎选型与失败日志
docs/benchmarks.md           llama.cpp 测试方法与原始数据
docs/engine-benchmarks.md    2026-12-09 四引擎同机横评
docs/basalt-matrix.md        2026-12-10 并发×spec 全矩阵与 1M 上下文
docs/faq.md                  常见问题（中英双语）
assets/charts/*.svg          19 张对比图表（明/暗双主题）
tools/generate_charts.py     图表生成脚本
benchmarks/run_bench.py      可复现测试脚本
benchmarks/basalt_matrix.py  Basalt 矩阵压测脚本
benchmarks/results.json      llama.cpp 原始结果
benchmarks/results-strata-iq4xs.json
benchmarks/results-basalt-nvfp4.json
benchmarks/results-magnitude-nvfp4.json
benchmarks/basalt-matrix.json / .csv / -rounds.csv
benchmarks/basalt-mtp-reference.json
benchmarks/basalt-long-context.json
scripts/start-qwen4-24g.bat  一键启动
```

## 9. 致谢

- 模型：[Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)（Apache-2.0）、[unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- 运行时：[ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) b12973
- 官方文档：[Unsloth — Qwen4 35B-A3B: How to Run Locally](https://unsloth.ai/docs/models/qwen4)

## 10. 搜索关键词

- `Qwen4-35B-A3B 24GB 显存 本地部署`
- `Qwen4 UD-IQ4_XS llama.cpp 速度测试`
- `Qwen4 GGUF RTX 5090 tokens per second`
- `UD-IQ4_XS vs UD-Q4_K_XL 精度对比`
- `Qwen4 engram PLE 显存优化`
- `llama-server draft-mtp speculative decoding benchmark`
- `Qwen4 OpenAI API 本地部署`
- `Qwen4 Strata 0.2.29 UD-IQ4_XS 速度测试`
- `Qwen4 Basalt NVFP4 5090 Laptop tok/s`
- `Qwen4 Magnitude NVFP4 基准测试`
- `Qwen4 llama.cpp Strata Basalt 对比`
