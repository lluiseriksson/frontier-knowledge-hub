# Cycle #2035 — QCD $C$-Parameter Two-Jet Vanishing & Planar $3/4$ Sudakov Shoulder (`arXiv:2612.11520`)

- **Paper:** Ugo Giuseppe Aglietti, Giancarlo Ferrera, Wan-Li Ju, Jiahao Miao, *The $C$-parameter at high precision in QCD: from the two-jet region to the Sudakov shoulder*, [`arXiv:2612.11520`](https://arxiv.org/abs/2612.11520) (`hep-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_qcd_c_parameter_sudakov_shoulder.py`](./verify_qcd_c_parameter_sudakov_shoulder.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/QcdCParameterSudakovShoulder.lean`](./lean/QcdCParameterSudakovShoulder.lean)

## Verified Core Results
1. **Lorentz-Invariant Null-Parton $C$-Parameter Exact Benchmarks (`main.tex`):** Evaluating $C = 3 - \frac{3}{2}\sum_{i,j} \frac{(p_i \cdot p_j)^2}{(p_i \cdot q)(p_j \cdot q)}$ on exact massless Minkowski 4-momenta $p_i^2 = 0$ with $q = \sum_i p_i$ verifies exact $C = 0$ on collinear two-jet configurations, exact Sudakov shoulder value $C = 3/4$ on the symmetric $120^\circ$ planar Mercedes-Benz 3-jet event, and non-negativity $0 \le C \le 3/4$ across planar 3-parton configurations.
2. **Sudakov Resummation Order Truncation:** Exact rational checks of perturbative expansion $K(\alpha_S) = 1 + \sum_n (\alpha_S/\pi)^n K_n$ monotonicity and momentum-conservation sum rules.
