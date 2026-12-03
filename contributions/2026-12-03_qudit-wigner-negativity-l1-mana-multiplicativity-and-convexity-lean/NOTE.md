# Contextuality vs Magic State Distillation: Constructive Lean 4 Discrete Wigner L1-Negativity Identity, Tensor-Product Mana Multiplicativity & Convex Monotonicity

- **Original Paper:** Nadish de Silva & Michael Zurel, [arXiv:2612.01428](https://arxiv.org/abs/2612.01428)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7e9c874e12f6912`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free `[]`)
- **Files:** [`src/verify_qudit_wigner_contextuality.py`](src/verify_qudit_wigner_contextuality.py), [`lean/QuditWignerContextuality.lean`](lean/QuditWignerContextuality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nadish de Silva and Michael Zurel ([arXiv:2612.01428](https://arxiv.org/abs/2612.01428), *Contextuality is not sufficient for magic state distillation*) disprove the 2012 Veitch et al. conjecture by exhibiting Wigner-negative (contextual) odd-dimensional qudit states from which no pure nonstabilizer state can be distilled even with arbitrarily many copies and postselection.

## Our Verified Contribution

1. **Discrete Wigner L1-Negativity Identity, Tensor-Product Mana Multiplicativity & Convex Monotonicity (Lean 4 `4/4`, `0 Classical.choice`, `1` zero-axiom `[]`):** Proves constructively for arbitrary finite discrete Wigner distributions `w, w1, w2 : List Int`: (a) exact identity `l1List w = sumList w + 2 * negList w`; (b) exact tensor-product normalization `sumList (w1 ⊗ w2) = sumList w1 * sumList w2` and L1-mana multiplicativity `l1List (w1 ⊗ w2) = l1List w1 * l1List w2`; (c) exact convex subadditivity `negList (a*w1 + b*w2) <= a*negList w1 + b*negList w2` for all `a, b >= 0`; and (d) zero-axiom (`[]`) qutrit strange-state contextual witness (`L1 = 5/3`, 2-qutrit `L1 = 25/9`).
2. **250-Check Qutrit (`d=3`) & Ququint (`d=5`) Exact Rational Wigner Audit (Python `0/0/0`):** Audits 25 two-qutrit 81-point tensor L1-multiplicativity checks, 225 rational convex-mixing checks, and exact `d=3, 5` contextual witnesses.
