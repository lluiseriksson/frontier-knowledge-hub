# Charged to neutral Kaon imbalance in nuclear collisions: Constructive Lean 4 Universal Isospin-Violation Spread proving charged kaon yield `kChg` and neutral kaon yield `kNeu` satisfy `min kChg kNeu + Int.natAbs ((kChg : Int) - (kNeu : Int)) = max kChg kNeu`, conserving exact isospin symmetry iff `kChg = kNeu`.

- **Original Paper:** Martin Rohrmoser, Francesco Giacosa, [arXiv:2612.05302](https://arxiv.org/abs/2612.05302)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66e4bc459a4a4f34`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kaon_chg_neut.py`](src/verify_kaon_chg_neut.py), [`lean/KaonChgNeut.lean`](lean/KaonChgNeut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Martin Rohrmoser, Francesco Giacosa ([arXiv:2612.05302](https://arxiv.org/abs/2612.05302), *Charged to neutral Kaon imbalance in nuclear collisions*) study Charged to neutral Kaon imbalance in nuclear collisions.

## Our Verified Contribution

1. **Universal Isospin-Violation Spread proving charged kaon yield `kChg` and neutral kaon yield `kNeu` satisfy `min kChg kNeu + Int.natAbs ((kChg : Int) - (kNeu : Int)) = max kChg kNeu`, conserving exact isospin symmetry iff `kChg = kNeu`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Heavy-Ion Collision Charged-vs-Neutral Kaon Isospin-Imbalance Identity) (Python `0/0/0`, `66e4bc459a4a4f34`):** exact-Q/integer verification.
