# Inverse & Strong Littlewood Conjectures (4/pi^2 Constant): Zero-Axiom [] Lean 4 >2.37x Improvement Bound, Exact All-N Interval Additive Energy & Sidon Holder Separation

- **Original Paper:** Abdulaziz E. Alsalem, [arXiv:2612.03970](https://arxiv.org/abs/2612.03970)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f6dfa33deccc6df`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_littlewood_l1_energy.py`](src/verify_littlewood_l1_energy.py), [`lean/LittlewoodL1Energy.lean`](lean/LittlewoodL1Energy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdulaziz E. Alsalem ([arXiv:2612.03970](https://arxiv.org/abs/2612.03970), *A Proof of the Inverse and Strong Littlewood Conjectures*) addresses Green's strong and inverse Littlewood conjectures, targeting the sharp Dirichlet-kernel constant `4/pi^2 ~ 0.40528` (improving the `0.1709` bound) in `||hat(1_A)||_1 >= (4/pi^2 - o(1)) log N` and characterizing near-extremal sets as bounded signed combinations of structured indicators.

## Our Verified Contribution

1. **Zero-Axiom `[]` `4/pi^2 > 2.37 * 0.1709` Rational Certification, Universal All-`N` Interval Additive Energy `3*E(I_N) = 2*N^3 + N` & Sidon Separation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact rational proof (via `pi < 355/113`) that `4/pi^2 > 51076/126025 > 40528/100000 > (237/100)*(1709/10000)`; (b) exact inductive closed form `3 * E(I_N) = 2*N^3 + N` for the additive energy of intervals `I_N = {0, ..., N - 1}` for EVERY `N : Nat`; and (c) strict separation `E(Sidon) = 2*N^2 - N < E(I_N)` for ALL `N >= 4` together with Holder's `L^1` lower bound `N^3 / (2*N^2 - N) > N / 2`.
2. **Exact Interval, Mian-Chowla Sidon & Cyclic Quadratic-Residue Parseval Audit (Python `0/0/0`):** Directly audits `E(I_N)` (`N = 1..30`), greedy Mian-Chowla Sidon sets (`N = 1..15`), exact rational bracket for `4/pi^2`, and cyclic Gauss-sum Parseval energy identities on `Q_p` (`p = 7, 11, 19, 23`).
