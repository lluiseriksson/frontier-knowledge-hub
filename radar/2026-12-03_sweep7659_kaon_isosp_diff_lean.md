# Sweep #7659 — Kaon isospin-symmetry difference in $pp$ and $AA$ collisions: Constructive Lean 4 Universal Isospin-Violation Yield Excess proving charged kaon yield `kChg` strictly exceeding neutral kaon yield `1 <= kNeut` (`kNeut < kChg`, `kChg + kNeut = kTot`) produces positive difference `kChg - kNeut` satisfying `(kChg - kNeut) + 2 * kNeut = kTot` and `kChg - kNeut < kTot`. (`arXiv:2611.41662`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** A.V. Guskov, G.I. Lykasov, A.I. Malakhov et al. ([arXiv:2611.41662](https://arxiv.org/abs/2611.41662))
- **Contribution:** `contributions/2026-12-04_kaon-isosp-diff-lean` (#7391)
- **Verification:** Python `0/0/0` (`4da69f9fb63bcadf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Isospin-Violation Yield Excess proving charged kaon yield `kChg` strictly exceeding neutral kaon yield `1 <= kNeut` (`kNeut < kChg`, `kChg + kNeut = kTot`) produces positive difference `kChg - kNeut` satisfying `(kChg - kNeut) + 2 * kNeut = kTot` and `kChg - kNeut < kTot`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Kaon Production Isospin-Symmetry Charged-Over-Neutral Yield Difference Identity) (`0/0/0`):** exact arithmetic audit (`4da69f9fb63bcadf`).
