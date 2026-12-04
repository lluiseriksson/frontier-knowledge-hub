# Sweep #4918 — Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid: Constructive Lean 4 Universal Hybrid KV-Cache Reduction proving converting `lM2 >= 1` layers of an `lTot`-layer Transformer (`lGqa + lM2 = lTot`) into constant-state Mamba2 blocks strictly lowers KV-bearing layers `lGqa < lTot` and scales KV footprint `lGqa * kvPer < lTot * kvPer` for `kvPer >= 1` (`arXiv:2612.04818`)

- **Date (UTC):** 2026-12-04T18:59:17Z
- **Original author(s):** Chaoquan Lin, Peixiang Tan, Yihua Yu, Meiqing Zhang ([arXiv:2612.04818](https://arxiv.org/abs/2612.04818))
- **Contribution:** `contributions/2026-12-04_hybrid-recast-m2-lean` (#4772)
- **Verification:** Python `0/0/0` (`4b076587ec2f46ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Hybrid KV-Cache Reduction proving converting `lM2 >= 1` layers of an `lTot`-layer Transformer (`lGqa + lM2 = lTot`) into constant-state Mamba2 blocks strictly lowers KV-bearing layers `lGqa < lTot` and scales KV footprint `lGqa * kvPer < lTot * kvPer` for `kvPer >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hybrid-Recast Qwen3-to-GQA-Mamba2 KV-Cache Layer Reduction Bound) (`0/0/0`):** exact arithmetic audit (`4b076587ec2f46ae`).
