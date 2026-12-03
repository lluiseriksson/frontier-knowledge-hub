# Integral Tate Conjecture for 1-Cycles & Rationally Connected Varieties: Constructive Lean 4 Universal Esnault Mod-q Congruence, Weil Betti Law & Zero-Axiom [] F_3 Quadric Kernel

- **Original Paper:** Zhiyu Tian & Zheng Xu, [arXiv:2612.03876](https://arxiv.org/abs/2612.03876)
- **Date (UTC):** 2026-12-03T09:22:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d08122a829acd17f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_integral_tate_rationally_connected.py`](src/verify_integral_tate_rationally_connected.py), [`lean/IntegralTateRationallyConnected.lean`](lean/IntegralTateRationallyConnected.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyu Tian and Zheng Xu ([arXiv:2612.03876](https://arxiv.org/abs/2612.03876), *Integral Tate conjecture for one-cycles and local-global principle for rationally connected varieties*) prove the integral Tate conjecture for 1-cycles on smooth projective SRC fibrations over curves over finite fields and deduce Colliot-Thelene's local-global principle for zero-cycles.

## Our Verified Contribution

1. **Universal Esnault Mod-`q` Point-Count Congruence for Split Del Pezzo Surfaces & Smooth Quadrics `P^1 x P^1`, Universal Weil-Betti Expansion & Zero-Axiom `[]` `F_3` Quadric Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `(q^2 + (1+r)q + 1) % q = 1` and `(q+1)^2 % q = 1` for all `q > 1`, and exhaustively counts all `16 = (3+1)^2` projective points of `x0*x3 = x1*x2` in `P^3(F_3)` with zero axioms.
2. **Exhaustive `F_2..F_7` Smooth Quadric, `F_2/F_5` Fermat Cubic & Esnault Mod-`q` Audit (Python `0/0/0`):** verifies exact point counts `(q+1)^2`, Fermat cubic counts `q^2+q+1`, and Weil Zeta Betti numbers `(1, 2, 1)`.
