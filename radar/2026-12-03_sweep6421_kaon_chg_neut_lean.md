# Sweep #6421 — Charged to neutral Kaon imbalance in nuclear collisions: Constructive Lean 4 Universal Isospin-Violation Spread proving charged kaon yield `kChg` and neutral kaon yield `kNeu` satisfy `min kChg kNeu + Int.natAbs ((kChg : Int) - (kNeu : Int)) = max kChg kNeu`, conserving exact isospin symmetry iff `kChg = kNeu`. (`arXiv:2612.05302`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Martin Rohrmoser, Francesco Giacosa ([arXiv:2612.05302](https://arxiv.org/abs/2612.05302))
- **Contribution:** `contributions/2026-12-04_kaon-chg-neut-lean` (#6208)
- **Verification:** Python `0/0/0` (`66e4bc459a4a4f34`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Isospin-Violation Spread proving charged kaon yield `kChg` and neutral kaon yield `kNeu` satisfy `min kChg kNeu + Int.natAbs ((kChg : Int) - (kNeu : Int)) = max kChg kNeu`, conserving exact isospin symmetry iff `kChg = kNeu`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Heavy-Ion Collision Charged-vs-Neutral Kaon Isospin-Imbalance Identity) (`0/0/0`):** exact arithmetic audit (`66e4bc459a4a4f34`).
