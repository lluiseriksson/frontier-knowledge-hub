# Sharp Upper Bounds for Critical Sets of Harmonic Functions (`arXiv:2612.11442`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of quadratic doubling-index bounds $\mathcal{H}^{n-2}(\mathcal{C}(u)\cap B_1) \le C_n \mathcal{N}^2$ and Radon measure density positivity (arXiv:2612.11442):

- Exact $\mathbb{Q}$ Taylor-bracketed verification of the Radon-measure coefficient $4\pi\log(2) s^2 - 2\pi s > 0$ for all vanishing orders $s \ge 1$.
- Verification of harmonic spherical-polynomial critical-set codimension-2 bounds, doubling index inequalities, and Remez-type $\log|\nabla u|$ bounds $C_{n,p}(1+\mathcal{N})$.

## Files
- `verify_critical_sets_harmonic_functions.py` — pure-stdlib zero-float harmonic doubling & Radon verifier.
- `lean/CriticalSetsHarmonicFunctions.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
