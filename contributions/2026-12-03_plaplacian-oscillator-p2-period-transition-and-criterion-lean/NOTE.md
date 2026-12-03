# Period Function of p-Laplacian Oscillators: Constructive Lean 4 Exact p=2 Period-Exponent Transition, Power-Potential V/(V')^2 Criterion & Energy Scaling Homogeneity

- **Original Paper:** Marta Garcia-Huidobro, Raul Manasevich & Jorge Novoa, [arXiv:2612.02103](https://arxiv.org/abs/2612.02103)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb2d9e3e28393f6f`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_plaplacian_period_transition.py`](src/verify_plaplacian_period_transition.py), [`lean/PLaplacianPeriodTransition.lean`](lean/PLaplacianPeriodTransition.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marta García-Huidobro, Raúl Manásevich, and Jorge Novoa ([arXiv:2612.02103](https://arxiv.org/abs/2612.02103), *The Period Function of `p`-Laplacian Oscillators: Monotonicity and a Unique Minimum*) prove a sharp transition at `p = 2` for the minimal period `T(E)` of 1D `p`-Laplacian oscillators via the monotonicity of `V / (V')^2`.

## Our Verified Contribution

1. **Exact `p = 2` Period-Exponent Transition, `V / (V')^2` Criterion Monotonicity & Energy Homogeneity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact `p = 2` trichotomy of the harmonic period exponent `1/2 - 1/p` (`p > 2` increasing, `p = 2` isochronous, `1 < p < 2` decreasing); (b) for power potentials `V(w) = c w^q`, `q = 2` satisfies `4 c V(w) = (V'(w))^2` (constant ratio `1/(4c)`), while for EVERY `q = k + 3 >= 3`, `0 < w1 < w2` strictly decreases `V / (V')^2`; and (c) exact degree-`p` homogeneity of the `p`-Laplacian first-integral energy `E_p(λ v, λ w) = λ^p E_p(v, w)` for ALL `p : Nat`!
2. **251-Check Exact Rational `p`-Laplacian Period & Energy Audit (Python `0/0/0`):** Audits 140 `V / (V')^2` criterion evaluations, 30 `p = 2` period-exponent transitions, and 81 energy-homogeneity checks.
