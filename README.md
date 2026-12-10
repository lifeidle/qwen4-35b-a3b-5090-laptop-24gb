<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/charts/dark/hero-summary.svg">
  <img src="docs/assets/charts/hero-summary.svg" alt="Qwen4 RTX 5090 Laptop 24GB 最快实测：829.5 tok/s 聚合解码">
</picture>

# Qwen4-35B-A3B · RTX 5090 Laptop 24GB

本地部署与多引擎实测仓库。当前最快结果来自 **Basalt 0.7.2 + NVFP4 + DFlash2 spec 6 + 8 并发**。

| 指标 | 结果 |
|---|---:|
| **最快聚合解码** | **829.5 tok/s**（5 轮中位数，719.3–844.3） |
| 单请求聚合 | **374.4 tok/s**（DFlash2 spec 8） |
| 单请求引擎内 decode | **440.9 tok/s**（DFlash2 spec 7） |
| 配置矩阵 | 并发 1–8 × spec 0–8，共 **72 组**，每组 5 轮 |
| 长上下文 | 实测通过 **1,048,446 tokens**，TTFT 117.6 s，decode 113.9 tok/s |
| 不换模型最佳 | **Strata 0.2.29 + UD-IQ4_XS**，代码 265 tok/s |
| 显存 | 24,463 MiB；最快配置峰值 22,332 MiB |

## 先看结论

- **追速度**：Basalt NVFP4，8 并发 + DFlash2 spec 6，**829.5 tok/s**
- **不换模型**：Strata 0.2.29 直接加载现有 UD-IQ4_XS，代码 **265 tok/s**
- **最稳配置**：Basalt NVFP4，6 并发 + spec 7，**733.5 tok/s**，CV 仅 1.37%
- **MTP 对照**：比 DFlash2 慢，单请求 315.8、8 并发 527.0 tok/s
- **质量**：UD-IQ4_XS 是 24GB GGUF 稳妥默认；NVFP4 更快，但量化保真度不同

## 文档

- [完整中文首页](docs/README.zh-CN.md)
- [Full English home](docs/README.en.md)
- [Basalt 并发 × spec 全矩阵 + 1M 上下文](docs/basalt-matrix.md)
- [四引擎横评：llama.cpp / Strata / Basalt / Magnitude](docs/engine-benchmarks.md)
- [基准方法](docs/benchmarks.md) · [量化选型](docs/quantization.md) · [引擎历史](docs/engine-selection.md) · [FAQ](docs/faq.md)

## 原始数据

- [Basalt 矩阵 JSON](docs/benchmarks/basalt-matrix.json) · [CSV](docs/benchmarks/basalt-matrix.csv) · [每轮数据](docs/benchmarks/basalt-matrix-rounds.csv)
- [MTP 对照](docs/benchmarks/basalt-mtp-reference.json) · [长上下文](docs/benchmarks/basalt-long-context.json)
- [四引擎原始数据目录](docs/benchmarks/)：Strata / Basalt / Magnitude / llama.cpp

在线页面：https://lifeidle.github.io/qwen4-35b-a3b-5090-laptop-24gb/
