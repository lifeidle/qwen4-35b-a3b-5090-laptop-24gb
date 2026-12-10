"""Generate the SVG charts used in README.md / README.zh-CN.md / README.en.md.

Pure standard library, no dependencies. Run: python tools/generate_charts.py
"""

from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets" / "charts"
OUT.mkdir(parents=True, exist_ok=True)
CURRENT_DIR = OUT

TEXT = "#1f2328"
MUTED = "#57606a"
GRID = "#d8dee4"
BG = "#ffffff"
BLUE = "#0969da"
GREEN = "#1a7f37"
RED = "#cf222e"
ORANGE = "#bf8700"
PURPLE = "#8250df"
GREY = "#8c959f"
CHIP = "#f0f3f6"
HEADROOM = "#daf0e2"
CALLOUT = "#eaf6ee"
WARN = "#fff4e6"
ONCOLOR = "#ffffff"


def set_theme(dark=False):
    """Switch module-level colors between GitHub light and dark palettes."""
    global TEXT, MUTED, GRID, BG, BLUE, GREEN, RED, ORANGE, PURPLE, GREY
    global CHIP, HEADROOM, CALLOUT, WARN, ONCOLOR
    if dark:
        TEXT, MUTED, GRID, BG = "#e6edf3", "#8b949e", "#30363d", "#0d1117"
        BLUE, GREEN, RED = "#58a6ff", "#3fb950", "#f85149"
        ORANGE, PURPLE, GREY = "#d29922", "#bc8cff", "#6e7681"
        CHIP, HEADROOM, CALLOUT, WARN = "#21262d", "#163827", "#12261a", "#302410"
        ONCOLOR = "#ffffff"
    else:
        TEXT, MUTED, GRID, BG = "#1f2328", "#57606a", "#d8dee4", "#ffffff"
        BLUE, GREEN, RED = "#0969da", "#1a7f37", "#cf222e"
        ORANGE, PURPLE, GREY = "#bf8700", "#8250df", "#8c959f"
        CHIP, HEADROOM, CALLOUT, WARN = "#f0f3f6", "#daf0e2", "#eaf6ee", "#fff4e6"
        ONCOLOR = "#ffffff"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def head(w=860, h=420, title=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
        f'<rect width="{w}" height="{h}" fill="{BG}"/>'
        f'<text x="24" y="34" font-family="system-ui,-apple-system,Segoe UI,sans-serif" '
        f'font-size="19" font-weight="700" fill="{TEXT}">{esc(title)}</text>'
    )


def txt(x, y, s, size=13, fill=TEXT, anchor="start", weight="400", family="system-ui,-apple-system,Segoe UI,sans-serif"):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>')


def rect(x, y, w, h, fill, rx=4, stroke=None, sw=1):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}/>'


def line(x1, y1, x2, y2, color=GRID, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{d}/>'


def save(name, parts):
    CURRENT_DIR.mkdir(parents=True, exist_ok=True)
    (CURRENT_DIR / name).write_text("\n".join(parts) + "\n</svg>\n", encoding="utf-8")
    print("wrote", CURRENT_DIR.name + "/" + name)


# 1. Prefill scaling ---------------------------------------------------------
def prefill_chart():
    w, h = 860, 390
    x0, y0, x1, y1 = 90, 300, 810, 80
    p = [head(w, h, "Prompt processing throughput — Qwen4 UD-IQ4_XS on RTX 5090 Laptop 24GB")]
    vals = [("2K", 3390.8, 2127), ("8K", 4032.7, 8275), ("16K", 4008.7, 16438), ("30K", 3765.7, 30059)]
    for v in (0, 1000, 2000, 3000, 4000, 4500):
        yy = y0 - (v / 4500) * (y0 - y1)
        p.append(line(x0, yy, x1, yy, GRID, 1))
        p.append(txt(x0 - 12, yy + 4, f"{v}", 12, MUTED, "end"))
    p.append(txt(24, (y0 + y1) / 2, "tokens/s", 13, MUTED, "middle"))
    points = []
    for i, (label, v, toks) in enumerate(vals):
        xx = x0 + 70 + i * 210
        yy = y0 - (v / 4500) * (y0 - y1)
        points.append((xx, yy))
        p.append(txt(xx, y0 + 26, f"{label}\n({toks:,} tok)".replace("\n", " "), 12, TEXT, "middle"))
        p.append(f'<circle cx="{xx}" cy="{yy}" r="6" fill="{BLUE}" stroke="#fff" stroke-width="2"/>')
        p.append(txt(xx, yy - 14, f"{v:,.0f}", 13, BLUE, "middle", "700"))
    p.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in points) + f'" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    p.append(txt(x0, 355, "Measured with llama-server timings; each long prompt is unique (no prefix cache).", 12, MUTED))
    save("prefill-by-length.svg", p)


# 2. Decode by scenario ------------------------------------------------------
def decode_chart():
    w, h = 860, 420
    p = [head(w, h, "Decode speed by scenario — MTP enabled (draft depth 1)")]
    rows = [
        ("Short chat (warm, 31 tok)", 84.2, GREY),
        ("Code / reasoning off", 133.4, BLUE),
        ("Code / reasoning low", 148.6, BLUE),
        ("Code / reasoning high", 157.3, GREEN),
        ("Code / MTP off (reference)", 121.3, ORANGE),
    ]
    x0, top, rowh = 300, 82, 58
    for i, (label, v, color) in enumerate(rows):
        y = top + i * rowh
        p.append(txt(x0 - 14, y + 20, label, 13, TEXT, "end"))
        p.append(rect(x0, y, 470, 26, CHIP, 5))
        p.append(rect(x0, y, 470 * v / 170, 26, color, 5))
        p.append(txt(x0 + 470 * v / 170 + 10, y + 19, f"{v:.1f} tok/s", 13, color, "start", "700"))
    for v in (0, 50, 100, 150):
        x = x0 + 470 * v / 170
        p.append(line(x, top - 8, x, top + len(rows) * rowh - 12, GRID, 1))
        p.append(txt(x, top + len(rows) * rowh + 8, str(v), 11, MUTED, "middle"))
    p.append(txt(x0 + 235, h - 18, "tokens per second", 12, MUTED, "middle"))
    save("decode-by-scenario.svg", p)


# 3. Concurrency -------------------------------------------------------------
def concurrency_chart():
    w, h = 860, 400
    p = [head(w, h, "Concurrent requests — aggregate throughput vs per-request speed")]
    groups = [(1, 122.7, 139.6), (2, 146.5, 95.0), (4, 156.3, 55.3)]
    x0, y0, top = 110, 310, 90
    p.append(line(x0, y0, 800, y0, MUTED, 1.5))
    p.append(txt(70, 200, "tok/s", 12, MUTED, "middle"))
    for v in (0, 50, 100, 150):
        y = y0 - v / 170 * (y0 - top)
        p.append(line(x0, y, 800, y, GRID, 1))
        p.append(txt(x0 - 12, y + 4, str(v), 11, MUTED, "end"))
    for i, (n, agg, per) in enumerate(groups):
        cx = 190 + i * 230
        for j, (val, color, label) in enumerate([(agg, BLUE, "aggregate"), (per, ORANGE, "per request")]):
            bw = 62
            x = cx - 70 + j * 75
            bh = val / 170 * (y0 - top)
            p.append(rect(x, y0 - bh, bw, bh, color, 4))
            p.append(txt(x + bw / 2, y0 - bh - 8, f"{val:.1f}", 12, color, "middle", "700"))
        p.append(txt(cx, y0 + 24, f"{n} request{'s' if n > 1 else ''}", 13, TEXT, "middle"))
    p.append(rect(590, 70, 14, 14, BLUE, 3))
    p.append(txt(610, 82, "aggregate tok/s", 12, TEXT))
    p.append(rect(590, 92, 14, 14, ORANGE, 3))
    p.append(txt(610, 104, "per-request tok/s (avg)", 12, TEXT))
    p.append(txt(x0, 370, "Batching raises total throughput ~27% from 1 to 4 requests, but each request slows down.", 12, MUTED))
    save("concurrency.svg", p)


# 4. MTP on/off --------------------------------------------------------------
def mtp_chart():
    w, h = 860, 380
    p = [head(w, h, "MTP speculative decoding — same code task, reasoning_effort=low")]
    x0, y0, top = 180, 290, 80
    items = [("MTP on (depth 1)", 148.6, GREEN), ("MTP off", 121.3, ORANGE)]
    for v in (0, 50, 100, 150):
        y = y0 - v / 170 * (y0 - top)
        p.append(line(x0, y, 780, y, GRID, 1))
        p.append(txt(x0 - 12, y + 4, str(v), 11, MUTED, "end"))
    for i, (label, v, color) in enumerate(items):
        x = 280 + i * 300
        bh = v / 170 * (y0 - top)
        p.append(rect(x, y0 - bh, 150, bh, color, 6))
        p.append(txt(x + 75, y0 - bh - 12, f"{v:.1f} tok/s", 16, color, "middle", "700"))
        p.append(txt(x + 75, y0 + 26, label, 13, TEXT, "middle"))
    p.append(rect(560, 112, 210, 52, CALLOUT, 8, GREEN, 1))
    p.append(txt(665, 134, "+22.5% faster", 17, GREEN, "middle", "700"))
    p.append(txt(665, 154, "draft accepted 193/204 (95%)", 11, GREEN, "middle"))
    p.append(txt(x0, 350, "With --spec-type none, llama.cpp ignores the packed blk.40 MTP layer (expected warnings).", 12, MUTED))
    save("mtp-on-off.svg", p)


# 5. Quant accuracy vs VRAM --------------------------------------------------
def quant_chart():
    w, h = 860, 480
    p = [head(w, h, "Quantization trade-off — accuracy vs weights in memory (Unsloth published eval)")]
    rows = [
        ("UD-IQ1_S", 89.6, 9.8, GREY),
        ("UD-IQ2_XS", 93.8, 13.0, GREY),
        ("UD-IQ3_XXS", 94.8, 17.2, GREY),
        ("UD-IQ4_XS  ← chosen", 95.2, 20.5, GREEN),
        ("UD-Q4_K_XL", 95.0, 24.7, BLUE),
        ("UD-Q6_K", 95.3, 29.2, GREY),
        ("UD-Q8_K_XL", 94.8, 40.5, GREY),
    ]
    x0, top, rowh = 250, 78, 52
    for i, (name, acc, vram, color) in enumerate(rows):
        y = top + i * rowh
        p.append(txt(x0 - 14, y + 20, name, 13, color if color == GREEN else TEXT, "end", "700" if color == GREEN else "400"))
        p.append(rect(x0, y, 420, 24, CHIP, 5))
        p.append(rect(x0, y, 420 * (acc - 88) / 8, 24, color, 5))
        p.append(txt(x0 + 420 * (acc - 88) / 8 + 10, y + 18, f"{acc}%", 12, color, "start", "700"))
        p.append(txt(790, y + 18, f"{vram} GB", 12, MUTED, "end"))
    p.append(txt(790, 72, "weights in memory", 11, MUTED, "end"))
    p.append(txt(x0, 455, "BF16 reference = 95.3%. Engram table kept out of VRAM/RAM budget in the 'weights' column.", 12, MUTED))
    save("quant-accuracy-vram.svg", p)


# 6. Public comparison -------------------------------------------------------
def public_comparison_chart():
    w, h = 860, 440
    p = [head(w, h, "Public reference numbers vs our measurement (different hardware & methods)")]
    groups = [
        ("This run: 5090 Laptop 24GB\nIQ4_XS", 4009, 157, GREEN),
        ("Unsloth: B200\nUD-IQ4_XS", 6148, 172, BLUE),
        ("Unsloth: RTX 5090 32GB\nUD-Q4_K_XL", 7533, 167, ORANGE),
    ]
    x0, y0, top = 120, 330, 90
    for v in (0, 2000, 4000, 6000, 8000):
        y = y0 - v / 8000 * (y0 - top)
        p.append(line(x0, y, 800, y, GRID, 1))
        p.append(txt(x0 - 12, y + 4, str(v), 11, MUTED, "end"))
    p.append(txt(36, 210, "pref tok/s", 12, MUTED, "middle"))
    for i, (label, prefill, decode, color) in enumerate(groups):
        cx = 220 + i * 230
        bh = prefill / 8000 * (y0 - top)
        p.append(rect(cx - 42, y0 - bh, 84, bh, color, 5))
        p.append(txt(cx, y0 - bh - 10, f"{prefill:,}", 13, color, "middle", "700"))
        p.append(txt(cx, y0 - bh - 28, f"tg {decode}", 12, color, "middle"))
        for k, part in enumerate(label.split("\n")):
            p.append(txt(cx, y0 + 24 + k * 16, part, 12, TEXT, "middle"))
    p.append(txt(x0, 405, "Prefill: our 16K chat request vs llama-bench pp4096; decode: our reasoning_high chat vs llama-bench tg128. Not apples-to-apples.", 11, MUTED))
    save("public-benchmark-comparison.svg", p)


# 7. VRAM budget -------------------------------------------------------------
def vram_chart():
    w, h = 860, 330
    p = [head(w, h, "VRAM budget on RTX 5090 Laptop (24,463 MiB)")]
    x0, y, barw = 80, 120, 700
    used = 20960
    total = 24463
    p.append(rect(x0, y, barw, 64, CHIP, 8))
    p.append(rect(x0, y, barw * used / total, 64, BLUE, 8))
    p.append(rect(x0 + barw * used / total, y, barw * (total - used) / total, 64, HEADROOM, 8))
    p.append(txt(x0 + barw * used / 2 / total, y + 39, "20,960 MiB used (85.7%)", 15, ONCOLOR, "middle", "700"))
    p.append(txt(x0 + barw * (used + total) / 2 / total, y + 39, "3,503 MiB", 12, GREEN, "middle", "700"))
    p.append(txt(x0, y + 100, "Model weights + MTP + Q8 KV cache + compute buffers", 12, MUTED))
    p.append(rect(x0, 235, 420, 42, WARN, 8, ORANGE, 1))
    p.append(txt(x0 + 14, 262, "PLE / engram table kept in host RAM: ~11.5 GB", 13, ORANGE))
    p.append(txt(x0, 307, "63.4 GiB system RAM available; no SSD read sits on the hot path after warm-up.", 12, MUTED))
    save("vram-budget.svg", p)


# 8. Engine decision ---------------------------------------------------------
def engine_chart():
    w, h = 860, 360
    p = [head(w, h, "Initial engine trial (2026-12-04) — historical baseline")]
    cards = [
        (40, "Strata 0.1.55", "pack built, engine rejected", "expert geometry is not whole blocks", RED),
        (315, "Basalt 0.3.3", "engine present, converter missing", "no tools/convert/convert.py in Win archive", ORANGE),
        (590, "llama.cpp b12973", "WORKS — chosen then", "qwen4exp + MTP + OpenAI API", GREEN),
    ]
    for x, name, status, detail, color in cards:
        p.append(rect(x, 80, 250, 220, BG, 10, color, 2))
        p.append(rect(x, 80, 250, 42, color, 10))
        p.append(rect(x, 108, 250, 14, color, 0))
        p.append(txt(x + 125, 108, name, 15, ONCOLOR, "middle", "700"))
        p.append(txt(x + 125, 152, status, 13, color, "middle", "700"))
        for k, chunk in enumerate([detail[i:i + 30] for i in range(0, len(detail), 30)]):
            p.append(txt(x + 125, 188 + k * 22, chunk, 12, MUTED, "middle"))
    p.append(txt(40, 335, "Bundled llama.cpp b10840 (2026-09) is too old: Qwen4 landed in PR #33626 on 2026-12-03.", 12, MUTED))
    save("engine-decision.svg", p)


# 9-14. Engine benchmark update (2026-12-09) -------------------------------
def grouped_bars(name, title, groups, series, maxv, ylabel, note, h=470):
    """Generic grouped bar chart. groups=[label,...]; series=[(name,color,values)]."""
    w = 900
    x0, x1, y0, top = 105, 860, h - 95, 92
    p = [head(w, h, title)]
    steps = 5
    for i in range(steps + 1):
        v = maxv * i / steps
        yy = y0 - (v / maxv) * (y0 - top)
        p.append(line(x0, yy, x1, yy, GRID, 1))
        p.append(txt(x0 - 12, yy + 4, f"{v:,.0f}", 11, MUTED, "end"))
    p.append(txt(26, (y0 + top) / 2, ylabel, 12, MUTED, "middle"))

    group_w = (x1 - x0) / len(groups)
    n = len(series)
    gap = 8
    bar_w = min(34, (group_w - 50 - gap * (n - 1)) / n)
    total_w = n * bar_w + (n - 1) * gap
    for gi, glabel in enumerate(groups):
        center = x0 + group_w * (gi + 0.5)
        for si, (sname, color, vals) in enumerate(series):
            v = vals[gi]
            bh = max(1, v / maxv * (y0 - top))
            x = center - total_w / 2 + si * (bar_w + gap)
            p.append(rect(x, y0 - bh, bar_w, bh, color, 4))
            p.append(txt(x + bar_w / 2, y0 - bh - 7, f"{v:,.0f}", 10, color, "middle", "700"))
        for k, part in enumerate(str(glabel).split("\n")):
            p.append(txt(center, y0 + 24 + k * 15, part, 12, TEXT, "middle"))

    lx = x0
    for sname, color, _ in series:
        p.append(rect(lx, 58, 12, 12, color, 3))
        p.append(txt(lx + 18, 69, sname, 11, TEXT))
        lx += 22 + len(sname) * 7
    p.append(txt(x0, h - 24, note, 11, MUTED))
    save(name, p)


def engine_decode_chart():
    grouped_bars(
        "engine-decode-comparison.svg",
        "Decode speed by engine — same RTX 5090 Laptop 24GB, 32K context",
        ["reasoning_off", "reasoning_low", "reasoning_high"],
        [
            ("llama.cpp UD-IQ4_XS", BLUE, [133.4, 148.6, 157.3]),
            ("Strata UD-IQ4_XS", GREEN, [258.7, 262.2, 265.0]),
            ("Basalt NVFP4", ORANGE, [344.0, 304.2, 335.5]),
            ("Magnitude NVFP4", PURPLE, [105.9, 130.5, 137.0]),
        ],
        360, "decode tok/s",
        "llama.cpp/Strata keep UD-IQ4_XS; Basalt/Magnitude use their own NVFP4 packs. Not a pure engine A/B.",
    )


def engine_prefill_chart():
    grouped_bars(
        "engine-prefill-comparison.svg",
        "Prompt processing by engine — RTX 5090 Laptop 24GB, 32K context",
        ["2K tokens", "8K tokens", "16K tokens", "30K tokens"],
        [
            ("llama.cpp UD-IQ4_XS", BLUE, [3391, 4033, 4009, 3766]),
            ("Strata UD-IQ4_XS", GREEN, [4960, 5699, 5819, 5926]),
            ("Basalt NVFP4", ORANGE, [8549, 15706, 15736, 15661]),
            ("Magnitude NVFP4", PURPLE, [1331, 3566, 2795, 1782]),
        ],
        16000, "prefill tok/s",
        "Basalt's NVFP4 pack has the fastest prompt path; Magnitude's official 14.7k tok/s was not reproduced here.",
    )


def engine_concurrency_chart():
    grouped_bars(
        "engine-concurrency-comparison.svg",
        "Aggregate throughput under concurrency — same benchmark suite",
        ["1 request", "2 requests", "4 requests"],
        [
            ("llama.cpp UD-IQ4_XS", BLUE, [122.7, 146.5, 156.3]),
            ("Strata UD-IQ4_XS", GREEN, [149.2, 174.8, 190.8]),
            ("Basalt NVFP4", ORANGE, [163.2, 244.3, 325.7]),
            ("Magnitude NVFP4", PURPLE, [57.7, 76.5, 90.8]),
        ],
        350, "aggregate decode tok/s",
        "Short Chinese writing prompts. Basalt scales best; Magnitude queuing/scheduling is the weakest here.",
    )


def engine_pack_chart():
    w, h = 900, 460
    p = [head(w, h, "Model packs and VRAM footprint — what each engine actually loaded")]
    rows = [
        ("llama.cpp · UD-IQ4_XS", "32.0 GB", "20,960 MiB", "85.7%", BLUE),
        ("Strata · UD-IQ4_XS", "32.0 GB", "21,990–22,024 MiB", "89.9–90.0%", GREEN),
        ("Basalt · NVFP4", "34.4 GB", "21,254–22,214 MiB", "88.4–90.8%", ORANGE),
        ("Magnitude · NVFP4", "44.8 GB", "22,164–22,290 MiB", "90.6–91.1%", PURPLE),
    ]
    x0, top, rowh = 330, 86, 78
    p.append(txt(x0 - 14, 72, "on disk", 11, MUTED, "end"))
    p.append(txt(590, 72, "peak VRAM", 11, MUTED, "end"))
    p.append(txt(810, 72, "utilisation", 11, MUTED, "end"))
    for i, (name, disk, vram, pct, color) in enumerate(rows):
        y = top + i * rowh
        p.append(rect(28, y, 820, 58, CHIP, 8))
        p.append(rect(28, y, 7, 58, color, 3))
        p.append(txt(48, y + 27, name, 13, color, "start", "700"))
        p.append(txt(48, y + 46, "GGUF / pack + PLE placement differ by engine", 11, MUTED))
        p.append(txt(x0 + 160, y + 36, disk, 13, TEXT, "end"))
        p.append(txt(590 + 160, y + 36, vram, 12, TEXT, "end"))
        p.append(txt(810 + 30, y + 36, pct, 12, MUTED, "end"))
    p.append(txt(28, h - 26, "All four fit 24GB, but Basalt/Magnitude require a different quant pack; Strata keeps the original UD-IQ4_XS GGUF.", 11, MUTED))
    save("engine-pack-vram.svg", p)


def engine_quality_chart():
    w, h = 900, 520
    p = [head(w, h, "Quality evidence — different suites, do not compare percentages directly")]
    cards = [
        (28, "UD-IQ4_XS", GREEN, [
            "Unsloth 300-question eval: 95.2%",
            "BF16 reference: 95.3%",
            "KLD 0.0532 · Top-1 91.83%",
            "Best 24GB GGUF balance",
        ]),
        (318, "Basalt NVFP4", ORANGE, [
            "vs vLLM BF16, 417 conversations",
            "KLD 0.0711 · Top-1 93.67%",
            "Code 97.62% · reasoning 97.79%",
            "Chat / multilingual ≈91%",
        ]),
        (608, "Magnitude NVFP4", PURPLE, [
            "RadixArk upstream task scores",
            "GSM8K 98.5% vs BF16 99.0%",
            "AIME 2025 88.33% = BF16",
            "No same-suite KLD published",
        ]),
    ]
    for x, name, color, lines in cards:
        p.append(rect(x, 86, 264, 330, BG, 10, color, 2))
        p.append(rect(x, 86, 264, 44, color, 10))
        p.append(rect(x, 114, 264, 16, color, 0))
        p.append(txt(x + 132, 115, name, 15, ONCOLOR, "middle", "700"))
        for k, line_text in enumerate(lines):
            p.append(txt(x + 18, 164 + k * 48, line_text[:36], 11, TEXT))
    p.append(rect(28, 446, 844, 44, WARN, 8, ORANGE, 1))
    p.append(txt(450, 474, "Rule of thumb: NVFP4 packs are faster; UD-IQ4_XS remains the safest quality/size default on 24GB.", 12, ORANGE, "middle", "700"))
    save("engine-quality-evidence.svg", p)


def engine_ranking_chart():
    w, h = 900, 430
    p = [head(w, h, "Final recommendation — RTX 5090 Laptop 24GB, 2026-12-09")]
    rows = [
        ("Fastest overall", "Basalt 0.7.2 + NVFP4", "344 tok/s code · 15.7k tok/s prefill · 326 tok/s @ c=4", ORANGE),
        ("No model swap", "Strata 0.2.29 + UD-IQ4_XS", "265 tok/s code · 5.9k tok/s prefill · 191 tok/s @ c=4", GREEN),
        ("Simplest / most stable", "llama.cpp + UD-IQ4_XS", "157 tok/s code · 4.0k tok/s prefill · OpenAI API", BLUE),
        ("Not recommended here", "Magnitude 0.3.23 + NVFP4", "137 tok/s code · 1.8k tok/s @ 30K · estimate missed", GREY),
    ]
    x0, top, rowh = 30, 82, 76
    for i, (rank, engine, detail, color) in enumerate(rows):
        y = top + i * rowh
        p.append(rect(x0, y, 840, 62, CHIP, 8))
        p.append(rect(x0, y, 8, 62, color, 3))
        p.append(txt(x0 + 26, y + 24, rank, 11, MUTED, "start", "700"))
        p.append(txt(x0 + 26, y + 45, engine, 14, color, "start", "700"))
        p.append(txt(x0 + 360, y + 37, detail, 12, TEXT))
    p.append(txt(x0, h - 24, "Speed winner changes the quantization. Keeping UD-IQ4_XS makes Strata the practical winner.", 11, MUTED))
    save("engine-ranking.svg", p)


# 15-19. Basalt matrix update -------------------------------------------------
def _matrix_data():
    import json
    root = Path(__file__).resolve().parents[1]
    matrix = json.loads((root / "benchmarks/basalt-matrix.json").read_text(encoding="utf-8"))
    mtp = json.loads((root / "benchmarks/basalt-mtp-reference.json").read_text(encoding="utf-8"))
    long = json.loads((root / "benchmarks/basalt-long-context.json").read_text(encoding="utf-8"))
    return matrix, mtp, long


def basalt_matrix_heatmap():
    matrix, _, _ = _matrix_data()
    rows = {(r["concurrency"], r["spec"]): r["aggregate_decode_tps"]["median"] for r in matrix["results"]}
    best = {}
    for c in range(1, 9):
        best[c] = max(range(9), key=lambda s: rows[(c, s)])
    w, h = 900, 500
    p = [head(w, h, "Basalt NVFP4 — aggregate decode tok/s by concurrency and DFlash2 spec")]
    x0, y0, cw, ch = 150, 104, 78, 40
    for s in range(9):
        p.append(txt(x0 + cw * (s + 0.5), y0 - 14, f"spec {s}", 11, MUTED, "middle"))
    for c in range(1, 9):
        y = y0 + (c - 1) * ch
        p.append(txt(x0 - 18, y + ch / 2 + 4, f"c={c}", 12, TEXT, "end"))
        for s in range(9):
            v = rows[(c, s)]
            fill = CHIP if v < 250 else BLUE if v < 450 else ORANGE if v < 650 else GREEN
            stroke = GREEN if best[c] == s else None
            p.append(rect(x0 + cw * s, y, cw - 4, ch - 4, fill, 5, stroke, 2 if stroke else 1))
            fg = TEXT if fill == CHIP else ONCOLOR
            p.append(txt(x0 + cw * (s + 0.5), y + ch / 2 + 4, f"{v:.0f}", 11, fg, "middle", "700"))
    lx = x0
    for label, color in [("<250", CHIP), ("250–449", BLUE), ("450–649", ORANGE), (">=650", GREEN)]:
        p.append(rect(lx, 456, 14, 14, color, 3))
        p.append(txt(lx + 20, 468, label, 11, TEXT))
        lx += 100
    p.append(txt(30, 44, "Green outline = best spec for that concurrency. spec 0/1 = drafting off.", 11, MUTED))
    save("basalt-matrix-heatmap.svg", p)


def basalt_best_per_concurrency():
    matrix, _, _ = _matrix_data()
    groups, vals = [], []
    for c in range(1, 9):
        r = max((x for x in matrix["results"] if x["concurrency"] == c), key=lambda x: x["aggregate_decode_tps"]["median"])
        groups.append(f"c{c}\nspec{r['spec']}")
        vals.append(r["aggregate_decode_tps"]["median"])
    grouped_bars(
        "basalt-best-per-concurrency.svg",
        "Best DFlash2 spec at each concurrency — aggregate tok/s",
        groups,
        [("best aggregate", BLUE, vals)],
        900,
        "aggregate tok/s",
        "Median of five measured rounds. Higher concurrency uses multiple simultaneous requests.",
        h=460,
    )


def basalt_spec_sweep():
    matrix, _, _ = _matrix_data()
    rows = {(r["concurrency"], r["spec"]): r["aggregate_decode_tps"]["median"] for r in matrix["results"]}
    grouped_bars(
        "basalt-spec-sweep.svg",
        "DFlash2 spec sweep at 1 / 4 / 8 concurrent requests",
        [f"spec {s}" for s in range(9)],
        [
            ("c=1", BLUE, [rows[(1, s)] for s in range(9)]),
            ("c=4", ORANGE, [rows[(4, s)] for s in range(9)]),
            ("c=8", GREEN, [rows[(8, s)] for s in range(9)]),
        ],
        900,
        "aggregate tok/s",
        "spec 0/1 disables drafting. spec 6–8 are the useful range on this machine.",
        h=470,
    )


def basalt_mtp_reference():
    matrix, mtp, _ = _matrix_data()
    rows = {(r["concurrency"], r["spec"]): r["aggregate_decode_tps"]["median"] for r in matrix["results"]}
    mtp_rows = {r["concurrency"]: r["aggregate_decode_tps"]["median"] for r in mtp["results"]}
    grouped_bars(
        "basalt-mtp-reference.svg",
        "DFlash2 versus MTP — reference at the best deployment shapes",
        ["c1 / spec 8", "c8 / spec 6"],
        [
            ("DFlash2", GREEN, [rows[(1, 8)], rows[(8, 6)]]),
            ("MTP", PURPLE, [mtp_rows[1], mtp_rows[8]]),
        ],
        900,
        "aggregate tok/s",
        "MTP is slower at both shapes: about -16% single stream and -36% at eight concurrent requests.",
        h=420,
    )


def basalt_long_context():
    _, _, long = _matrix_data()
    data = [(r["actual_prompt_tokens"], r["prompt_tps"], r["decode_tps"]) for r in long["results"]]
    labels = [f"{n/1024:.0f}K" if n < 1_000_000 else "1M" for n, _, _ in data]
    w, h = 900, 540
    p = [head(w, h, "Long context on RTX 5090 Laptop — 32K to 1M tokens")]
    x0, x1 = 90, 830
    top_y0, top_y1 = 250, 80
    bot_y0, bot_y1 = 490, 320
    p.append(txt(30, 172, "prefill tok/s", 12, MUTED, "middle"))
    p.append(txt(30, 410, "decode tok/s", 12, MUTED, "middle"))
    for v in (0, 5000, 10000, 15000):
        yy = top_y0 - v / 16000 * (top_y0 - top_y1)
        p.append(line(x0, yy, x1, yy, GRID, 1))
        p.append(txt(x0 - 10, yy + 4, f"{v:,}", 10, MUTED, "end"))
    for v in (0, 150, 300, 450):
        yy = bot_y0 - v / 500 * (bot_y0 - bot_y1)
        p.append(line(x0, yy, x1, yy, GRID, 1))
        p.append(txt(x0 - 10, yy + 4, str(v), 10, MUTED, "end"))
    n = len(data)
    for i, (label, (_, prefill, decode)) in enumerate(zip(labels, data)):
        cx = x0 + (i + 0.5) * (x1 - x0) / n
        bw = 58
        bh = prefill / 16000 * (top_y0 - top_y1)
        p.append(rect(cx - bw / 2, top_y0 - bh, bw, bh, BLUE, 4))
        p.append(txt(cx, top_y0 - bh - 8, f"{prefill:,.0f}", 10, BLUE, "middle", "700"))
        bh2 = decode / 500 * (bot_y0 - bot_y1)
        p.append(rect(cx - bw / 2, bot_y0 - bh2, bw, bh2, GREEN, 4))
        p.append(txt(cx, bot_y0 - bh2 - 8, f"{decode:.0f}", 10, GREEN, "middle", "700"))
        p.append(txt(cx, 510, label, 11, TEXT, "middle"))
    p.append(txt(x0, 292, "All requests passed; 1M means 1,048,446 actual prompt tokens (target 1,048,400).", 11, MUTED))
    save("basalt-long-context.svg", p)


def hero_chart():
    """Top-of-README dashboard: the 829.5 tok/s result with supporting context."""
    w, h = 1200, 650
    p = [head(w, h, "Fastest result on this machine · Qwen4-35B-A3B · RTX 5090 Laptop 24GB")]

    # Hero number panel
    p.append(rect(24, 62, 526, 250, BG, 14, GREEN, 2))
    p.append(txt(50, 100, "FASTEST AGGREGATE  /  最快聚合速度", 13, GREEN, weight="700"))
    p.append(txt(50, 214, "829.5", 112, GREEN, weight="700"))
    p.append(txt(330, 210, "tok/s", 34, TEXT, weight="700"))
    p.append(txt(50, 248, "8 concurrent requests · median of 5 rounds", 14, MUTED))
    p.append(rect(50, 270, 474, 30, CALLOUT, 8, GREEN, 1))
    p.append(txt(287, 290, "Basalt 0.7.2 · NVFP4 · DFlash2 · spec 6", 13, GREEN, "middle", "700"))

    # Spec sweep panel
    p.append(rect(574, 62, 602, 250, BG, 12, GRID, 1))
    p.append(txt(598, 96, "DFlash2 spec sweep  /  spec 扫描", 15, TEXT, weight="700"))
    rows = [
        ("8 concurrent · spec 6", 829.5, GREEN),
        ("7 concurrent · spec 8", 760.4, BLUE),
        ("6 concurrent · spec 7", 733.5, ORANGE),
        ("1 concurrent · spec 8", 374.4, PURPLE),
    ]
    x0, top, rowh = 598, 124, 42
    for i, (label, value, color) in enumerate(rows):
        y = top + i * rowh
        p.append(txt(x0, y + 17, label, 12, TEXT))
        p.append(rect(x0 + 250, y + 3, 280, 22, CHIP, 5))
        p.append(rect(x0 + 250, y + 3, 280 * value / 850, 22, color, 5))
        p.append(txt(x0 + 538, y + 19, f"{value:.1f}", 12, color, "end", "700"))

    # Cross-engine panel
    p.append(rect(24, 334, 650, 282, BG, 12, GRID, 1))
    p.append(txt(48, 368, "Cross-engine at 4 concurrent requests  /  同并发跨引擎", 15, TEXT, weight="700"))
    rows = [
        ("Basalt NVFP4", 645.8, GREEN),
        ("Strata UD-IQ4_XS", 190.8, BLUE),
        ("llama.cpp UD-IQ4_XS", 156.3, ORANGE),
        ("Magnitude NVFP4", 90.8, PURPLE),
    ]
    x0, top, rowh = 48, 398, 50
    for i, (label, value, color) in enumerate(rows):
        y = top + i * rowh
        p.append(txt(x0, y + 18, label, 12, TEXT))
        p.append(rect(x0 + 210, y + 4, 380, 24, CHIP, 5))
        p.append(rect(x0 + 210, y + 4, 380 * value / 700, 24, color, 5))
        p.append(txt(x0 + 598, y + 21, f"{value:.1f} tok/s", 12, color, "end", "700"))

    # Facts panel
    p.append(rect(698, 334, 478, 282, BG, 12, GRID, 1))
    p.append(txt(722, 368, "Measured facts  /  实测要点", 15, TEXT, weight="700"))
    facts = [
        ("72", "configs: c=1–8 × spec=0–8"),
        ("5", "measured rounds per config"),
        ("76.3%", "DFlash2 draft acceptance at best c8"),
        ("22,332 MiB", "VRAM at the 829.5 tok/s config"),
        ("~1.048M", "long-context request passed"),
        ("93.67%", "NVFP4 top-1 agreement vs BF16"),
    ]
    for i, (big, small) in enumerate(facts):
        col, row = i % 2, i // 2
        x = 722 + col * 230
        y = 402 + row * 68
        p.append(rect(x, y, 214, 56, CHIP, 8))
        p.append(txt(x + 14, y + 25, big, 19, GREEN if i in (0, 2, 4) else BLUE, weight="700"))
        p.append(txt(x + 14, y + 45, small, 10, MUTED))
    p.append(txt(24, 635, "Spec 0/1 disable drafting. Aggregate tok/s includes prompt and HTTP wall time; engine-only decode is higher.", 11, MUTED))
    save("hero-summary.svg", p)


def generate_all():
    hero_chart()
    prefill_chart()
    decode_chart()
    concurrency_chart()
    mtp_chart()
    quant_chart()
    public_comparison_chart()
    vram_chart()
    engine_chart()
    engine_decode_chart()
    engine_prefill_chart()
    engine_concurrency_chart()
    engine_pack_chart()
    engine_quality_chart()
    engine_ranking_chart()
    basalt_matrix_heatmap()
    basalt_best_per_concurrency()
    basalt_spec_sweep()
    basalt_mtp_reference()
    basalt_long_context()


if __name__ == "__main__":
    set_theme(False)
    CURRENT_DIR = OUT
    generate_all()
    set_theme(True)
    CURRENT_DIR = OUT / "dark"
    generate_all()
