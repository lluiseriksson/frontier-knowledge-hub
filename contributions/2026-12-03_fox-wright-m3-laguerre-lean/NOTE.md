# Fox--Wright Function m=3 (Craven--Csordas Conjecture 3.17): Constructive Lean 4 Universal Strict Decay of Laguerre Multiplier Sequence (3n)!/(4n)! (All n : Nat), Universal Turan Log-Concavity & Zero-Axiom [] n=0..3 Kernel

- **Original Paper:** Fábio Rodrigues Lucas, [arXiv:2612.02702](https://arxiv.org/abs/2612.02702)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c68a3173b79605d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fox_wright_m3_laguerre.py`](src/verify_fox_wright_m3_laguerre.py), [`lean/FoxWrightM3Laguerre.lean`](lean/FoxWrightM3Laguerre.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fábio Rodrigues Lucas ([arXiv:2612.02702](https://arxiv.org/abs/2612.02702), *The Fox-Wright function in the case m = 3*) proves Craven--Csordas Conjecture 3.17 for m = 3, establishing that {(3n)!/(4n)!} is a meromorphic Laguerre multiplier sequence.

## Our Verified Contribution

1. **Universal Strict Decay of the `m = 3` Fox--Wright Laguerre Multiplier Sequence (`(3n+1)*(3n+2)*(3n+3) < (4n+1)*(4n+2)*(4n+3)*(4n+4)` for EVERY `n : Nat`), Universal 2nd-Order Turan Log-Concavity from Ratio Drop & Zero-Axiom `[]` `n=0..3` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively universal monotonic decay and Turan log-concavity.
2. **Exact Rational Terms `gamma_0..6` (`1, 1/4, 1/56, 1/1320, ...`) & Strict Turan Inequalities (`5/5`) Audit (Python `0/0/0`):** certifies exact Laguerre-Polya multiplier ratios.
