# Idempotent Measures & Generic Transitivity in NSOP1 Groups (`arXiv:2611.31342`)

- **Paper:** Daniel Max Hoffmann, *Idempotent generically stable measures in $\mathrm{NSOP}_1$ groups* (`arXiv:2611.31342`).
- **Core Mechanisms:**
  1. **Symmetry Reduction (`prop:symmetry-reduction`):** On a type-definable group $G$, every global fim idempotent is generically transitive (concentrates on $\mathrm{Stab}_{\mathrm{r}}(\mu)$) if and only if every global fim idempotent satisfies $\check{\mu} = \mu$ via the rectangular-band identities ($\rho := \mu * \delta_b \implies \mu*\rho=\rho,\ \rho*\mu=\mu,\ \rho*\rho=\rho$).
  2. **Symmetrizing Operator Separation (`lem:separation`):** Setting $\mu = \nu * \check{\nu}$ (self-dual) and $(Rf)(z) = \nu_y(f(zy^{-1}))$, idempotence gives $R^2 = R$ and $\nu(R\mathbf{1}_D) = \mu(\mathbf{1}_D)$. Putting
     $$f = \frac{1 + \mathbf{1}_D - R\mathbf{1}_D}{2} \in [0,1]$$
     forces $Rf = \tfrac{1}{2}$ everywhere and $\nu(f) = \tfrac{1}{2} + \tfrac{\nu(D) - \mu(D)}{2} > \tfrac{1}{2}$, yielding a uniform separation $A = \nu(h) > B = \sup_z Rh(z)$.
  3. **Continuous Comb Criterion (`lem:comb`):** Strong tree-indiscernibility plus consistent branches ($0$-comb) vs inconsistent $k$-distant sibling forks ($(k-1)$-comb) yields a maximal consistent $m \le k-2$ comb whose $(A_i, B_i)$ sequences trigger $\mathrm{SOP}_1$ in $T^R$ via $r = m+1$ and indices $t_i = (r,r)^i$.
  4. **Sharp Averaging Threshold (`clm:asymmetry-forks`):** With $\varepsilon = (A - B)/8$, $c = (A+B)/2 = B + 4\varepsilon$, the fim uniform sample bound $|\tfrac{1}{k}\sum_{i=1}^k h(a(y_i b)^{-1}) - \nu_y(h(a(yb)^{-1}))| < \varepsilon$ plus $\nu^{(k)}(\Theta) > 1 - \varepsilon$ bounds any $k$ distant siblings average by $B + 2\varepsilon < B + 4\varepsilon = c$, forcing an inconsistent min formula and contradiction to $\mathrm{NSOP}_1$.
- **Artifacts:**
  - Exact rational verifier: `verify_nsop1_fim_idempotent_measures.py`
  - Zero-axiom Lean 4 formalization: `Nsop1FimIdempotentMeasures.lean`
