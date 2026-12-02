# Exact All-$j$ Logarithmic Jacobi Perturbation Law & Unconditional No-PST Theorem for Riemann Quantum Walks

- **Original Paper:** J. L. E. da Silva and D. L. Ferreira, *"Quantum walks on graphs associated with the Riemann zeta function"* (Riemann-zero Jacobi chains and PST analysis), [arXiv:2612.02253](https://arxiv.org/abs/2612.02253) (2026).
- **Author Attribution Policy:** The Riemann-zero spectral measure, tridiagonal Lanczos chain construction, Theorem 2(i) ($j=1$ asymptotic), Theorem 3 (conditional no-PST under Linear Independence), and Remark (line 540) belong to J. L. E. da Silva and D. L. Ferreira (arXiv:2612.02253). Our contribution proves an exact all-$j$ perturbation law and an unconditional (zero-LI) no-PST strengthening.

## Summary of New Results

1. **Exact All-$j$ Logarithmic Jacobi Perturbation Law (Extending Theorem 2(i) from $j=1$ to All $j \ge 1$):**
   Using the shifted Jacobi Beta measure $(\alpha + 1) x^\alpha\,dx$ on $[0, 1]$ at $\alpha = 1/\tau_n$, we derive and certify symbolically over $\mathbb{Q}[\varepsilon]/(\varepsilon^2)$ for $j = 1, \dots, 12$ (and prove universally in Lean 4 for ALL $j \ge 1$):
   $$a_j^{(n)}/\gamma_n = \frac{1}{2} + \frac{\delta_{j,1}}{4\tau_n} + O(\tau_n^{-2}), \qquad \left(b_j^{(n)}/\gamma_n\right)^2 = \frac{j^2}{4(4j^2 - 1)}\left(1 - \frac{1}{j(4j^2 - 1)\tau_n}\right) + O(\tau_n^{-2}).$$
   Notably, the $O(1/\tau_n)$ diagonal shift vanishes **identically** for every $j \ge 2$.

2. **Unconditional No-PST Theorem (Zero Linear-Independence Assumption; Refuting Line 540 Remark):**
   - **Degree-$2(j-1)$ Polynomial Obstruction:** Perfect state transfer $1 \to j$ requires $|p_{j-1}(\lambda_r)| = 1$ at all $n$ distinct eigenvalues $\lambda_r$, so $p_{j-1}(x)^2 - 1$ (degree $2(j-1)$) has $n$ distinct roots — unconditionally impossible for ALL $2 \le j \le \lfloor (n+1)/2 \rfloor$ with **zero** LI hypothesis!
   - **End-to-End PST ($1 \to n$) Mirror-Symmetry Obstruction:** Forces mirror symmetry of the chain (unconditionally refuted for $n = 3, \dots, 10$ via pure-$\mathbb{Q}$ Lanczos on the first Riemann zeros).
   - **Complete Unconditional Ruling Out for $n = 3, 4$:** Proves via the quadratic-symmetry lemma `pst_n4_j3_forces_mirror_symmetry` that for $n = 3, 4$, PST $1 \to j$ is unconditionally impossible for **every** $j \ge 2$ without LI.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Verifier:** `verify_riemann_quantum_walk_sharp.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: f643cbb3d40ed127`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `RiemannQuantumWalkSharp.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `1` ZERO-AXIOM theorem).
