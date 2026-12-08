# Capacity Growth Criterion for Stochastic Completeness of Symmetric Regular Dirichlet Forms (Cycle #1490)

- **Source paper:** `arXiv:2612.07489` (*Analysis of Dirichlet Forms I: Stochastic Completeness*, Yanlong Ding, Xueping Huang, Shiping Liu, Chiyu Zhou)
- **Verification suite:** [verify_dirichlet_capacity_completeness.py](verify_dirichlet_capacity_completeness.py) (exact `fractions.Fraction` Beurling–Deny graph Dirichlet forms, radial resistor-ladder capacities, truncated resolvent conservation $\alpha G_\alpha 1 = 1$, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [DirichletCapacityCompleteness.lean](lean/DirichletCapacityCompleteness.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For a regular symmetric Dirichlet form $(\mathcal{E}, \mathcal{F})$ on $L^2(X, \mu)$ with zero killing measure, Beurling–Deny decomposition $\mathcal{E}(u,v) = \int \mathrm{d}\Gamma^c(u,v) + \frac{1}{2}\iint (\widetilde u(x)-\widetilde u(y))(\widetilde v(x)-\widetilde v(y))J(\mathrm{d}x,\mathrm{d}y)$, and continuous radial function $\rho$ satisfying `(R.1)` and `(R.2)` ($\Gamma^c(\rho) \le M_c\mu$, $\int (1 \wedge |\rho(x)-\rho(y)|^2) J \le M_j\mu$):

1. **Zero-Order Capacity Growth Criterion (`thm:full-capacity`):**
   If $\int_1^\infty \frac{r\,\mathrm{d}r}{\log(e + \mathrm{Cap}_0^{\mathcal{E}}(B_r(\rho)))} = \infty$, then the minimal Markov semigroup is stochastically complete ($P_t 1 = 1$ $\mu$-a.e., equivalently $\alpha G_\alpha 1 = 1$). On any discrete weighted graph with zero killing, exact series resistance computes $\mathrm{Cap}_0^{\mathcal{E}}(B_r) = \bigl(\sum_{k=r}^{\infty} c_k^{-1}\bigr)^{-1}$ while linear Lipschitz cutoffs $\chi_r(x) = \max(0, \min(1, 2 - \rho(x)/r))$ give $\mathrm{Cap}_0^{\mathcal{E}}(B_r) \le \mathcal{E}(\chi_r, \chi_r) \le C V_{2r}(\rho)$, strictly sharper than Grigor'yan's volume test when boundary conductances thin faster than shell volume.

2. **Recovering Grigor'yan–Sturm–Folz Volume Criteria (`cor:volume`) & Truncated Jump Envelope:**
   Under quadratic radial bounds $V_r \le e^{C r^2}$, the integral series diverges logarithmically like $\sum_{r=1}^R \frac{1}{r}$, whereas finite-energy super-Gaussian series $\sum r / \log(e + e^{r^4})$ converge.
