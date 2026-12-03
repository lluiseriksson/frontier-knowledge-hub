# Pathwise Nonuniqueness in the Rough Heston Model: Constructive Lean 4 Square-Root Splitting, Fractional Volterra Scaling beta = 2H+1, Immigrant Subadditivity & Riccati Completion

- **Original Paper:** Eyal Neuman, [arXiv:2612.02277](https://arxiv.org/abs/2612.02277)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0d2b23ae0ec962a`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_rough_heston_nonuniqueness.py`](src/verify_rough_heston_nonuniqueness.py), [`lean/RoughHestonNonuniqueness.lean`](lean/RoughHestonNonuniqueness.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eyal Neuman ([arXiv:2612.02277](https://arxiv.org/abs/2612.02277), *Pathwise Nonuniqueness in the Rough Heston Model*) constructs two distinct nonnegative continuous solutions to the rough Heston square-root Volterra variance equation driven by the same Brownian motion from the same initial variance, via an immigrant decomposition and singular zero-boundary limits of the fractional Riccati equation.

## Our Verified Contribution

1. **Square-Root Splitting, Rough Volterra Escape Exponent `beta = 2H+1`, Immigrant Subadditivity & Riccati Completion (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) exact Peano square-root two-solution splitting (`v_1(t) = 0` vs `v_2(t) = (c^2/4) t^2` both solving `(v')^2 = c^2 v` with `v(0) = 0`, yet `v_2 > v_1` for all `t > 0`); (b) exact Rough Heston Volterra scaling `beta = 2*alpha = 2*H + 1 in (1, 2)` for every rough Hurst index `0 < H < 1/2` (strictly faster zero-boundary escape than classical Heston `beta = 2`); (c) exact immigrant square-root subadditivity `(a + b)^2 = a^2 + b^2 + 2ab >= a^2 + b^2`, strict iff `a > 0 and b > 0`; and (d) exact fractional Riccati quadratic completion `psi^2 - 2 lam psi - 2u = (psi - lam)^2 - (lam^2 + 2u) >= -(lam^2 + 2u)`.
2. **388-Check Rough Heston Scaling, Immigrant & Riccati Audit (Python `0/0/0`):** Audits `16` Peano splitting checks, `253` rough Hurst indices `H in (0, 1/2)`, `25` immigrant subadditivity pairs, and `64` fractional Riccati completions.
