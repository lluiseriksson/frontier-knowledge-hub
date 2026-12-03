# Sweep #536 — Non-Asphericity of Strata of Abelian Differentials: Constructive Lean 4 Principal-Stratum Maximality (dim PH <= 4g-4) & Genus-One Signature Lower Bound (s >= 5) (`arXiv:2612.02401`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Dawei Chen, Jingyin Huang & Yu Qiu ([arXiv:2612.02401](https://arxiv.org/abs/2612.02401))
- **Contribution:** `contributions/2026-12-03_abelian-differentials-principal-stratum-dim-and-genus1-signatures-lean` (#520)
- **Verification:** Python `0/0/0` (`6aa78dc2371009ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Principal-Stratum Maximality & Genus-One Signature Lower Bound (Lean 4 `2/2`, `0 Classical.choice`):** proves `dim PH(κ) <= 4g - 4` (sharp on `1^{2g-2}`) for all `g >= 2` and `#pos >= 1, #neg >= 1, len(μ) >= 5` under `thm:intro-numeric`.
  - **375-Case Strata & Signature Audit (`0/0/0`):** exhaustively verifies all `294` partitions for `g = 2..8` and `81` balanced coprime genus-1 signatures.
