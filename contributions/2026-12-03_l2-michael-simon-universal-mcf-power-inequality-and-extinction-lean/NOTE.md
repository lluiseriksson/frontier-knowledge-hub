# L^2 Michael-Simon Inequality & Mean Curvature Flow Extinction: Constructive Lean 4 Universal Power Inequality 2(x^n-y^n) <= n x^{n-2}(x^2-y^2) & Sharp Telescoping Extinction Bound

- **Original Paper:** Qin Deng, [arXiv:2612.02235](https://arxiv.org/abs/2612.02235)
- **Date (UTC):** 2026-12-03T02:44:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e9c9a78a73e0788`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_l2_michael_simon_mcf.py`](src/verify_l2_michael_simon_mcf.py), [`lean/L2MichaelSimonMCF.lean`](lean/L2MichaelSimonMCF.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qin Deng ([arXiv:2612.02235](https://arxiv.org/abs/2612.02235), *An L^2 Michael--Simon inequality in manifolds with nonnegative Ricci curvature*) proves an `L^2` Michael-Simon Sobolev inequality for closed hypersurfaces in manifolds with `Ric >= 0` and positive asymptotic volume ratio via partial balayage, deducing a maximal smooth existence time upper bound `T_max <= (n/2) C_MS A(0)^{2/n}` for mean curvature flow and an extension of Topping's intrinsic diameter bound.

## Our Verified Contribution

1. **Universal All-Dimension MCF Power Inequality & Sharp Telescoping Extinction Bound (Lean 4 `4/4`, `0 Classical.choice`):** Proves purely constructively by induction on dimension `n = m + 2 >= 2` (zero calculus, zero floats): (a) strict decrease of the critical `L^2` Michael-Simon Sobolev exponent `2* = 2n/(n-2)` for `n >= 3`; (b) **universal exact power inequality** `2(x^n - y^n) <= n x^{n-2}(x^2 - y^2)` for ALL `n >= 2` and ALL `x >= y >= 0`; (c) single-step MCF squared-radius drop: `C(x^n - y^n) >= dt * x^{n-2}` implies `n C (x^2 - y^2) >= 2 dt`; and (d) **exact telescoping discrete MCF extinction time bound** `2 * totalTime <= n * C * x_0^2 = n * C * A_0^{2/n}` for ANY valid MCF trajectory in EVERY dimension `n >= 2`.
2. **Exact Sobolev, All-Dimension Power & Round-Sphere Benchmark Audit (Python `0/0/0`):** Audits `32` Sobolev exponents, `396` `(n, x, y)` power-inequality pairs (`n = 2..12`), `9` full multi-step MCF trajectories (`n = 2..10`), and `42` exact shrinking round-sphere `S^n(R_0)` sharp benchmarks `T_sphere = R_0^2/(2n)`.
