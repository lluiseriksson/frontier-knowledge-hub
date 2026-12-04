# Sweep #3238 — DLA: Decomposed Latent Attention for Looped Language Models: Constructive Lean 4 Universal KV-compression dominance proving storing one full-dimensional loop mean (`dFull`) plus `1 <= L` compressed residuals (`dComp < dFull`) strictly saves KV memory over storing `L + 1` uncompressed loop states (`dFull + L * dComp < (L + 1) * dFull`) (`arXiv:2612.02990`)

- **Date (UTC):** 2026-12-04T04:51:27Z
- **Original author(s):** Zhenhe Wu, Weihua He, Xinlai Kang, Yaping Jin, Haoyu Wang, Hanlin Xu ([arXiv:2612.02990](https://arxiv.org/abs/2612.02990))
- **Contribution:** `contributions/2026-12-03_dla-looped-kv-lean` (#3147)
- **Verification:** Python `0/0/0` (`7d41b917547fad93`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal KV-compression dominance proving storing one full-dimensional loop mean (`dFull`) plus `1 <= L` compressed residuals (`dComp < dFull`) strictly saves KV memory over storing `L + 1` uncompressed loop states (`dFull + L * dComp < (L + 1) * dFull`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DLA Decomposed Mean-Plus-Residual Looped-LLM KV-Cache Memory Dominance) (`0/0/0`):** exact arithmetic audit (`7d41b917547fad93`).
