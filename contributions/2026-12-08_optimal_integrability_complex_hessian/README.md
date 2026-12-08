# Optimal Integrability of $m$-Subharmonic Functions and Complex Hessian Equations (`arXiv:2612.11316`)

- **Cycle:** `#1855` | **Contrib:** `#18366` | **Domain:** `math.CV` (Several Complex Variables & Potential Theory)
- **Paper:** *Optimal integrability of $m$-subharmonic functions and complex Hessian equations*, `arXiv:2612.11316`
- **Python Verifier:** [`verify_optimal_integrability_complex_hessian.py`](./verify_optimal_integrability_complex_hessian.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/OptimalIntegrabilityComplexHessian.lean`](./lean/OptimalIntegrabilityComplexHessian.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Volume--Capacity Exponent Window (`Thm. cap`, `Thm. main`):** On Hermitian manifolds $(X, \omega)$ of dimension $n$ and Hessian order $2 \le m < n$, capacity-to-volume domination $\mathrm{Vol}_\omega(E) \le C_a (\mathrm{Cap}_{m,\chi,\omega}(E)/M)^a$ holds for every exponent $1 < a < \frac{n}{n-m}$, while unique uniform $L^\infty$ solutions to $H_{\chi,m}(u) = M g\, dV$ ($V - C \le u \le V$) require $g \in L^p$ above $p > \frac{n}{m}$.
2. **Duality of Critical Exponents ($\frac{n}{m}$ vs $\frac{n}{n-m}$):** Exact rational duality identities linking Hessian Sobolev/integrability threshold $P_{m,n}$ with the conjugate capacity dimension ratio $\frac{n}{n-m}$.
3. **Uniform $L^p$ Local Domination (`Thm. flat`, `Thm. metric`):** Subharmonic comparison $\left(\int_B |u|^p dV\right)^{1/p} \le C \int_D |u| dV$ and homogeneous Hessian scaling $H_m(\lambda u) = \lambda^m H_m(u)$ on diagonal Hermitian forms.
