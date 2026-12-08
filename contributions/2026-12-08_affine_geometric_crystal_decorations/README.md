# 2612.08517 — Decoration Functions for Affine Geometric Crystals Associated to Cominuscule Representations

- **Paper:** Masato Okado, *Decoration functions for affine geometric crystals associated to cominuscule representations*, `arXiv:2612.08517`
- **Core Results Formalized & Verified:**
  1. **Schubert-Cell Birational Geometric Crystal (`eici`, `eps-gamma`, `phi`, `prop:birat`, `th:affine-geom-cry`)**: Exact $\mathbb{C}^\times$-actions $e_i^c$ on $B_{\mathbf{i}}^- = \{Y_{i_1}(c_1)\cdots Y_{i_l}(c_l)\}$ satisfying group action $e_i^{c_1} e_i^{c_2} = e_i^{c_1 c_2}$, $\gamma_i(e_i^c(x)) = c^2\gamma_i(x)$, $\varepsilon_i(e_i^c(x)) = c^{-1}\varepsilon_i(x)$, $\varphi_i(e_i^c(x)) = c\varphi_i(x)$, and Verma braid relations ($a_{ij} = 0$, $a_{ij} = a_{ji} = -1$, $a_{ij}=-2, a_{ji}=-1$), plus $\sigma$-induced $e_0^c, \gamma_0, \varepsilon_0$.
  2. **Heap Decoration Function (`hat`, `def of dec-func`, `dec-func`, `th:main`)**: With dilated invariants $\hat{\gamma}_i = t^{\delta_{i,0}-\delta_{i,i_1}}\gamma_i$, $\hat{\varepsilon}_i = t^{\delta_{i,i_1}}\varepsilon_i$, $\hat{\varphi}_i = t^{\delta_{i,0}}\varphi_i$, the heap-poset rational function
     $$f(x) = \frac{x_1}{t} + \sum_{p \lessdot q \in P_w} \frac{x_q}{x_p} + \frac{1}{x_l}$$
     satisfies $f(e_i^c(x)) = f(x) + \frac{c-1}{\hat{\varepsilon}_i(x)} + \frac{c^{-1}-1}{\hat{\varphi}_i(x)}$ identically over $\mathbb{Q}$ for $A_n^{(1)}$ minuscule heaps and type-$B$ / $D_1$ heaps.
  3. **Tropicalization / Ultra-Discretization & KR Polytopes**: Exact $\min$-plus tropicalization maps $f(x) \le 0$ to the level-$s$ ($s = \mathrm{trop}(t)$) Kirillov–Reshetikhin / Gelfand–Tsetlin polytope inequalities $0 \le x_l \le \dots \le x_1 \le s$, settling Chul-hee Lee's dilation conjecture.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_affine_geometric_crystal_decorations.py` -> exact rational (`Fraction`) checks of $e_i^c$, Verma braid identities, `dec-func` / `th:main` difference formula, and tropicalized KR polytope cardinalities (`OVERALL: ALL PASS`).
  - `lean lean/AffineGeometricCrystalDecorations.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
