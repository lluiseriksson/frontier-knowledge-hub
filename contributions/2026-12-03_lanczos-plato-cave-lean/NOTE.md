# Repeated Lanczos Eigenvectors in Plato's Cave: Constructive Lean 4 Universal Exponential Band-Isolation Amplification (0 < d*r^k < d*r^(k+1)), Zero-Axiom [] Oblique-Projection Iterated Idempotency & Chebyshev Kernel

- **Original Paper:** Andrew V. Knyazev, [arXiv:2612.00429](https://arxiv.org/abs/2612.00429)
- **Date (UTC):** 2026-12-03T15:43:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`90f4a1360f2278d4`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lanczos_plato_cave.py`](src/verify_lanczos_plato_cave.py), [`lean/LanczosPlatoCave.lean`](lean/LanczosPlatoCave.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrew V. Knyazev ([arXiv:2612.00429](https://arxiv.org/abs/2612.00429), *Repeated Lanczos eigenvectors as reflections in Plato's cave*) models finite-precision Lanczos via lifted Hilbert-space dilations and oblique projections, proving exponential Chebyshev band-isolation defect amplification exceeding 10^151 on 24-step binary32 runs.

## Our Verified Contribution

1. **Universal Exponential Band-Isolation Amplification (`r >= 2, d > 0 -> 0 < d*r^k < d*r^(k+1)`), Zero-Axiom `[]` Oblique-Projection Iterated Idempotency (`repeat P (k+1) x = P x`) & Zero-Axiom `[]` Chebyshev `T_2(2)=7, T_3(2)=26, T_4(2)=97` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves exact inductive amplification and projection compression.
2. **Exact-Q Chebyshev `T_10(2) = 262,087` & `24`-Step `> 10^151` Audit (Python `0/0/0`):** checks exact integer recurrence and exponential threshold.
