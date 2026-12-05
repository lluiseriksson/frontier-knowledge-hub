# Kaon isospin-symmetry difference in $pp$ and $AA$ collisions: Constructive Lean 4 Universal Isospin-Violation Yield Excess proving charged kaon yield `kChg` strictly exceeding neutral kaon yield `1 <= kNeut` (`kNeut < kChg`, `kChg + kNeut = kTot`) produces positive difference `kChg - kNeut` satisfying `(kChg - kNeut) + 2 * kNeut = kTot` and `kChg - kNeut < kTot`.

- **Original Paper:** A.V. Guskov, G.I. Lykasov, A.I. Malakhov et al., [arXiv:2611.41662](https://arxiv.org/abs/2611.41662)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4da69f9fb63bcadf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kaon_isosp_diff.py`](src/verify_kaon_isosp_diff.py), [`lean/KaonIsospDiff.lean`](lean/KaonIsospDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A.V. Guskov, G.I. Lykasov, A.I. Malakhov et al. ([arXiv:2611.41662](https://arxiv.org/abs/2611.41662), *Kaon isospin-symmetry difference in $pp$ and $AA$ collisions*) study Kaon isospin-symmetry difference in $pp$ and $AA$ collisions.

## Our Verified Contribution

1. **Universal Isospin-Violation Yield Excess proving charged kaon yield `kChg` strictly exceeding neutral kaon yield `1 <= kNeut` (`kNeut < kChg`, `kChg + kNeut = kTot`) produces positive difference `kChg - kNeut` satisfying `(kChg - kNeut) + 2 * kNeut = kTot` and `kChg - kNeut < kTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Kaon Production Isospin-Symmetry Charged-Over-Neutral Yield Difference Identity) (Python `0/0/0`, `4da69f9fb63bcadf`):** exact-Q/integer verification.
