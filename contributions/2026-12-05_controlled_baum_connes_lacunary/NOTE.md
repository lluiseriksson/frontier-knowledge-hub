# Controlled Baum--Connes Transfer, Lacunary Hyperbolicity & Rapid Decay Pushdown (arXiv:2611.36244)

- **Source:** Vadim Alekseev and Martin Finn-Sell, *Controlled analytic properties and the Baum--Connes conjecture*, [arXiv:2611.36244](https://arxiv.org/abs/2611.36244).
- **Domain:** Functional Analysis & Geometric Group Theory / Quantitative $K$-Theory

## Core Technical Mechanism
1. **Unconditional Injectivity for Lacunary Hyperbolic Groups (`thm:intro-weak-equivalence`, `thm:intro-injectivity`):** Lifting finite-propagation cycles across an asymptotically faithful covering sequence $\{G_m \to G\}_m$ produces an injective $*$-homomorphism $B \rtimes_r G \hookrightarrow \prod_m B \rtimes_r G_m / \bigoplus_m B \rtimes_r G_m$ whenever the approximants possess uniform operator norm localisation (which holds unconditionally for $\delta_m$-hyperbolic $G_m$ with finite asymptotic dimension), proving Baum--Connes injectivity with arbitrary separable $G$-$C^*$-coefficients $B$ in both degrees.
2. **Rips Transport & Defect Scale Inequalities (`fig:directions`, `eq:fir`):** For $\delta$-hyperbolic $G_m$ with classifying scale $d_\delta = 32\delta + 20$, Rips classes and polynomial indices descend whenever $16 d_\delta < R_m$ (isometry radius $R_m$). For a finite homotopy of propagation $t$ and active matrix size $N$, self-adjoint defects ($p^2 - p$, $u^*u - 1$, $uu^* - 1$) double their propagation to $2t$ and require fast-growing injectivity radii $R_m \ge m F_S(\delta_m, m)$ with $2t \lceil \log(2eNt) \rceil \le R_m$.
3. **Rapid Decay Norm Pushdown Constant (`prop:rd-pushdown`):** Under ball-form rapid decay constants $(C, s)$, any self-adjoint $b \in M_N(\mathbb{C}H)$ supported in $B_H(e, r)$ satisfying $r \lceil \log(e N r) \rceil \le R$ obeys $\|\pi(b)\| \le K \|b\|$ with explicit amplification bound $K = C e^{2s + 1/2}$.
4. **Expander Embeddings with Ordinary Baum--Connes (`sec:intro`):** Sparse graphical small cancellation subsequences with controlled piece overlap realize groups containing isometrically embedded large-girth expanders (failing coarse embeddability & Baum--Connes with coefficients) that nevertheless satisfy fast-growing injectivity radii and the full ordinary reduced Baum--Connes isomorphism over $\mathbb{C}$.

## Files
- `verify_controlled_baum_connes_lacunary.py`: zero-float exact rational/integer verification of Rips classifying scale $d_\delta = 32\delta + 20$, transport threshold $16 d_\delta < R_m$, logarithmic defect bound $2t \lceil \log(2eNt) \rceil \le R_m$ via exact upper rational bounds on $\ln(n)$, lacunary sparsity ratios $\delta_m / R_m \to 0$, and rapid decay constant growth.
- `ControlledBaumConnesLacunary.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
