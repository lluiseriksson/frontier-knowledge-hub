# Recaman's Sequence at High Altitude: Zero-Axiom [] Lean 4 Kernel Evaluation a(0..20), Strict Game-Ratio Hierarchy 1/14 < 3/26 < 1/6 < 1/2 & All-Rational Monotonicity

- **Original Paper:** Clement Chardine, [arXiv:2612.03291](https://arxiv.org/abs/2612.03291)
- **Date (UTC):** 2026-12-03T05:43:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95cca72178d663dd`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_recaman_high_altitude.py`](src/verify_recaman_high_altitude.py), [`lean/RecamanHighAltitude.lean`](lean/RecamanHighAltitude.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Clement Chardine ([arXiv:2612.03291](https://arxiv.org/abs/2612.03291), *Recaman's sequence at high altitude*) studies Recaman's sequence `a(0) = 0, a(n) = a(n-1) - n` (if `>= 0` and unvisited) else `a(n-1) + n`, introduces an altitude-game lower bound `f(c) = (c - 1)/(2c + 2)` on the density of high-altitude visits, and analyzes thresholds `1/14 < 3/26 < 1/6 < 1/2`.

## Our Verified Contribution

1. **Zero-Axiom `[]` Kernel Recaman Evaluation `a(0..20)`, Strict Hierarchy `1/14 < 3/26 < 1/6 < 1/2` & Constructive All-Rational Monotonicity (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact kernel execution certifying `a(0..20) = [0,1,3,6,2,7,13,20,12,21,11,22,10,23,9,24,8,25,43,62,42]`; (b) **ZERO-AXIOM `[]`** exact cross-multiplied strict hierarchy `1/14 < 3/26 < 1/6 < 1/2`; and (c) universal strict monotonicity `f(c_1) < f(c_2)` and universal upper ceiling `f(c_1) < 1/2` for ALL rational slopes `1 <= c_1 < c_2`.
2. **Exact 1,001-Term Recaman Trajectory & Chardine Game-Formula Audit (Python `0/0/0`):** Computes `a(0..1000)` exactly with zero floats, verifies all backward/forward jump parity laws, duplicate visit counts, and exact rational `f(c) = (c-1)/(2c+2)` convergence to `1/2`.
