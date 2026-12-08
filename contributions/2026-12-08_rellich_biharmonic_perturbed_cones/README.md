# Linear Biharmonic Dirichlet Problems on Perturbed Cones Involving the Rellich Potential (`arXiv:2612.11285`)

- **Cycle:** `#1879` | **Contrib:** `#18390` | **Domain:** `math.AP` (Analysis of PDEs & Geometric Inequalities)
- **Paper:** *Linear biharmonic Dirichlet problems on perturbed cones involving the Rellich potential*, `arXiv:2612.11285`
- **Python Verifier:** [`verify_rellich_biharmonic_perturbed_cones.py`](./verify_rellich_biharmonic_perturbed_cones.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/RellichBiharmonicPerturbedCones.lean`](./lean/RellichBiharmonicPerturbedCones.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Optimal Rellich Constant & Spherical Reduction (`Eq. Rellich`, `Eq. md(omega)`):** On cones $\mathcal{C} = \{x : x/|x| \in \omega\} \subset \mathbb{R}^d \setminus \{0\}$, the optimal biharmonic Rellich quotient $\mu_0(\mathcal{C}) = m_d(\omega)$ equals the shifted spherical biharmonic eigenvalue $(\Delta_\sigma \varphi - \gamma_d \varphi)^2$ with $\gamma_d = \frac{d(d-4)}{4}$ and $R_d = \gamma_d^2 = \frac{d^2(d-4)^2}{16}$ ($R_d > 0$ for $d \ge 5$, vanishing at critical dimension $d = 4$).
2. **Bulging vs Punctured Cone Spectral Dichotomy (`Eq. lambda*`, `Eq. mu-cone-`):** On punctured cones $\Omega = \mathcal{C} \setminus K$ ($0 \notin K$), $\mu_\lambda(\Omega) = \mu_0(\mathcal{C})$ for $\lambda \le 0$ and collapses to $-\infty$ for $\lambda > 0$, whereas bulging perturbations $\Omega = \mathcal{C} \cup \Omega_0$ ($\mathrm{dist}(0, \Omega_0) > 0$) generate an attainable spectral threshold $\lambda_\Omega^*$.
3. **Biharmonic--Hessian Equivalence (`Eq. D=Delta`):** Exact discrete/Fourier verification of $\int_\Omega (\Delta u)^2 dx = \int_\Omega |D^2 u|^2 dx$ via double integration by parts on periodic domains and exact polynomial diagonal checks.
