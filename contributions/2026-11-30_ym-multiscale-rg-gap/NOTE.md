# Beyond Single-Scale Bakry–Émery in Lattice Yang–Mills Theory: Spectral–Casimir Compression, Weak-Coupling Global-LSI Obstructions, Non-Abelian Covariant Frustration Gaps, & Multiscale Polchinski–Riccati Gap Preservation

- **Date (UTC):** `2026-11-30`
- **Companion Public Repository (Full PDF + TeX + Lean 4 + Tests):** [`lluiseriksson/ym-multiscale-rg-gap`](https://github.com/lluiseriksson/ym-multiscale-rg-gap)
- **Frontier Intakes Upgraded:** Piazza–Shen (`arXiv:2610.35286v1`), Abdelghani–Bauerschmidt–Bodineau–Dagallier (`arXiv:2609.28091v2`), Bruned–Laubie–Minguella (`arXiv:2608.31049v1`), Zhongpu Qiu (`arXiv:2611.35889v1`), Ito (1985).
- **Cross-Repo Bridges:** `THE-ERIKSSON-PROGRAMME` (`AmosClosure`, `poincare-wall`, `MarginalUVMassGap`), `magnetic-laplacian-frustration-geometry`, `riccati-schatten-contraction`, `lqr-riccati-loewner-geometry`, `functional-operator-fredholm-geometry`.
- **Verification Status:**
  - **Lean 4.36.0** (`lean/YMMultiscaleRGGap.lean`): **18/18 theorems PASS** (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
  - **AST-Pure Zero-Float Python Verifier** (`src/verify_ym_multiscale_rg.py`): **4/4 SHA-256 certificates PASS** (`float_literals = 0`, `float_calls = 0`, master SHA-256 `a5a3b65a011d7dc6`).
  - **Adversarial Pytest Suite** (in `lluiseriksson/ym-multiscale-rg-gap`): **14/14 PASS** across $\mathrm{SU}(2)$, $\mathrm{SU}(3)$, $\mathrm{SU}(N)$, 3D/$5\times 5$ tori, and 4D Migdal–Kadanoff flows.
  - **Publication PDF**: Compiled cleanly via Tectonic 0.17.0 (`paper/main.pdf`, 3 native pgfplots vector figures).

## Four Main Theorems

1. **Theorem 1 (Spectral–Casimir Compression of 2D $\mathrm{SU}(N)$ All-Coupling LSI & Exact All-$N$ Schwinger–Dyson Gap):**
   - Exact 4-line all-$N$, all-$\beta$ Schwinger–Dyson gap: $1 - c_{\mathrm{fund}}(\beta) \ge \frac{N^2-1}{2N^2\beta + N^2 - 1}$ (asymptotically sharp) and $|c_\lambda(\beta)| \le \frac{2N(N^2-1)\beta}{C_2(\lambda)}$ for every $\lambda \neq 0$.
   - Replaces Piazza–Shen's Doeblin minorization ($n \sim e^{8\beta}$) with Amos–Bessel Peter–Weyl contraction, compressing 2D $\mathrm{SU}(2)$ Wilson block area to $n_*(\beta) = O(\beta \log(2+\beta))$ ($>10^{170}\times$ compression at $\beta = 50$: $n_* = 1{,}050$ vs $10^{173}$) and collapsing 2D $C_{\mathrm{LS}}$ from double-exponential to single-exponential $\exp(O(\beta^2\log(2+\beta)))$.
2. **Theorem 2 (Weak-Coupling Global-LSI Obstruction Dichotomy):**
   - Complete classification of flat constant-plaquette Wilson saddles: $\nabla V(U) = 0, \Hess V(U) = 0$ has solutions in $\mathrm{SU}(N)$ iff $4 \mid N$ (zero in $\mathrm{SU}(2), \mathrm{SU}(3)$; $C_{\mathrm{LS}} \ge c_{N,d}\beta^{1/3}$ for all $d \ge 2$ when $4 \mid N$).
   - Explicit smooth gauge-invariant $\mathbb{Z}_2$-sector witness on $(\mathbb{Z}/L\mathbb{Z})^d$ ($d \ge 2, L \ge 2$) proves $C_{\mathrm{LS}}(\mu^{\mathrm{adj}}) \ge C_{\mathrm{P}}(\mu^{\mathrm{adj}}) \ge c(L,d)\beta^{-3dL^d}e^{\frac{3}{4}\beta}$ even in 2D where the physical mass gap is strictly positive.
3. **Theorem 3 (Non-Abelian Covariant Frustration Gap & Strict Kato 1-Loop Determinant Domination):**
   - Exact closed-form $\mathrm{SU}(2)$ non-commutativity gap $\kappa_{\mathrm{nc}}(W_1, W_2) \ge \frac{2\|[W_1,W_2]\|_{\mathrm{HS}}^2}{(4-(\Tr W_1)^2)+(4-(\Tr W_2)^2)}$, giving a **volume-uniform** ground-state spectral gap $\lambda_0(\Delta_U^{\mathrm{adj}}) \ge \frac{1}{16}\min_x \kappa_{\mathrm{nc}}(U_{p_{12}(x)}, U_{p_{13}(x)})$ on $(\mathbb{Z}/L\mathbb{Z})^d$ ($d \ge 3$), bypassing the flat Poincaré wall (`ARR-2026-3Q0VH7PMNV8C9VQE`).
   - All-$N$ Kato resolvent domination and strict 1-loop determinant bound $\log\frac{\det(\Delta_U^{\mathrm{adj}}+m^2)}{\det(-\Delta_0+m^2)^{N^2-1}} \ge \frac{2N^2}{(2d+m^2)^4}\sum_p (1 - \frac{1}{N^2}|\Tr U_p|^2)$.
4. **Theorem 4 (Multiscale Polchinski–Riccati Basel Bifurcation & 4D Hierarchical $\mathrm{SU}(2)$ Curvature-Driven Confinement):**
   - Exact $K$-scale entropy telescoping and sharp $O(g_k^4)$-vs-$O(g_k^2)$ asymptotic-freedom bifurcation via rational Basel telescoping $\sum_{m=1}^K (bm+c_0)^{-2} < (bc_0)^{-1}$, plus perturbed Riccati–Schur Loewner floor preservation.
   - Unconditional 4D hierarchical (Migdal–Kadanoff) $\mathrm{SU}(2)$ curvature-driven asymptotic freedom $\Delta\beta = -\frac{1}{2} + O(\beta^{-1})$ (vs $\Delta\beta = 0$ for flat $\mathrm{U}(1)$), carrying every $\beta_0 \in (0,\infty)$ into the strong-coupling Bakry–Émery basin in $K(\beta_0) = 2\beta_0 + O(1)$ steps.

> **Epistemic Scope:** No proof of the 4D hypercubic Clay Millennium problem is claimed; Section 6 of `paper/main.tex` isolates the exact remaining 2-loop non-planar commutator bound on $\mathbb{Z}^4$.
