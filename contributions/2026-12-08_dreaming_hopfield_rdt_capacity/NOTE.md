# Dreaming Hopfield Dynamics: Woodbury Spectral Contraction & RDT Capacity Thresholds (Cycle #1479)

- **Source paper:** `arXiv:2612.07754` (*Capacity of dreaming Hopfield dynamics -- an RDT view*, Mihailo Stojnic)
- **Verification suite:** [verify_dreaming_hopfield_rdt_capacity.py](verify_dreaming_hopfield_rdt_capacity.py) (exact `fractions.Fraction`, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [DreamingHopfieldRdtCapacity.lean](lean/DreamingHopfieldRdtCapacity.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For $m$ binary patterns stacked as rows of $\bar{G} \in \{-1, +1\}^{m \times n}$ with normalized sphere states $x \in S_H^n = \{\pm 1/\sqrt{n}\}^n$ and dreaming duration parameter $t \ge 0$, Stojnic studies the regularized coupling matrix (Eq. `eq:ex0b0` and Eq. `eq:modsubvar`):
$$\mathcal{G}(t) = (1+t)\bar{G}^T \left(I_m + \frac{t}{n}\bar{G}\bar{G}^T\right)^{-1} \bar{G}, \qquad \mathcal{G}^{(1)}(t) = (1+t)\bar{G}^T\bar{G}, \qquad \mathcal{G}^{(2)}(t) = \bar{G}^T \left(I_m + \frac{t}{n}\bar{G}\bar{G}^T\right)^{-1} \bar{G}.$$

1. **Exact Woodbury Push-Through & Spectral Contraction Law:**
   Over $\mathbb{Q}$, $\mathcal{G}(t) = (1+t)\left(I_n + \frac{t}{n}\bar{G}^T\bar{G}\right)^{-1} \bar{G}^T\bar{G}$. Every nonzero eigenvalue $\lambda > 0$ of $\frac{1}{n}\bar{G}^T\bar{G}$ maps under $\frac{1}{n}\mathcal{G}(t)$ to the Möbius spectral filter
   $$\phi_t(\lambda) = \frac{(1+t)\lambda}{1 + t\lambda}.$$
   Consequently:
   - $\phi_0(\lambda) = \lambda$ recovers classical Hebbian-Hopfield coupling;
   - $\phi_t(1) = 1$ leaves orthogonal pattern blocks invariant ($\mathcal{G}(t) = \bar{G}^T\bar{G}$ on orthogonal rows);
   - For $0 < \lambda < 1$, $\phi_t(\lambda)$ increases strictly in $t$ toward $1$; for $\lambda > 1$, $\phi_t(\lambda)$ decreases strictly in $t$ toward $1$;
   - Condition-number compression: $|\phi_t(\lambda_2) - \phi_t(\lambda_1)| = \frac{(1+t)|\lambda_2 - \lambda_1|}{(1+t\lambda_1)(1+t\lambda_2)}$.

2. **Subvariant Decompositions & Exact Quadratic Basin Geometry:**
   $\mathcal{G}(t) = (1+t)\mathcal{G}^{(2)}(t)$, and $\mathcal{G}(t) - \bar{G}^T\bar{G} = t \bar{G}^T (I_m + \frac{t}{n}\bar{G}\bar{G}^T)^{-1}(I_m - \frac{1}{n}\bar{G}\bar{G}^T)\bar{G}$. On any Hamming ball $\|x - g^{(1)}\|_2^2 = 4\delta$ with $k$ coordinate flips out of $n$, $\delta = k/n$ and $x^T g^{(1)} = 1 - 2\delta$.

3. **Non-Orthogonal Pattern Retrieval & RDT Capacity Ladder:**
   Exact rational sequential Hopfield dynamics $\bar{x}_i(k+1) = \mathrm{sign}((\mathcal{G}(t)\bar{x}(k))_i - \mathcal{G}_{ii}(t)\bar{x}_i(k))$ monotonically decrease/preserve the energy landscape $-\bar{x}^T\mathcal{G}(t)\bar{x}$ and rescue retrieval on correlated patterns where classical $t=0$ Hebbian couplings fail, tracking the paper's monotone RDT capacity sequence:
   $$\alpha_c^{(1)}(0) = 0.1379 < \alpha_c^{(2)}(0) = 0.138186 < \alpha_c^{(1)}(1) = 0.387 < \alpha_c^{(1)}(5) = 0.75 < 1 < \alpha_c^{(1)}(200) = 1.0595 < \alpha_c^{(1)}(\infty) = 1.07.$$
