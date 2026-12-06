# Small Scale Index Theory, Scalar Curvature, and Gromov's Simplicial Norm (`arXiv:2508.14791`, Cycle #1063)

- **Paper:** *Small Scale Index Theory, Scalar Curvature, and Gromov's Simplicial norm*, Qiaochu Ma and Guoliang Yu (`arXiv:2508.14791`).
- **Core Results:**
  1. **Quantitative Small-Scale Simplicial Norm Bound (Thm. 1.1):** If $(M^m, g)$ has spin universal cover $\widetilde{M}$, $\inf Sc \ge k_0$, $\mathrm{Inj}(\widetilde{M}) \ge i_0$, local ball volume $\le V_0$, and $\mathrm{Vol}(M) \le V_1$, then
     $$\|\widehat{A}^{[i]}(TM) \cap [M]\|_{\ell^1} \le C_m \big(|k_0|^{m/2} + i_0^{-m}\big)^{m-i+1} V_0^{m-i} V_1.$$
  2. **$C^0$-Stable Aspherical Bound (Thm. 1.2):** For closed oriented aspherical $M$, unit-ball Dirichlet isoperimetric constant $\mathrm{ID}(B^{\widetilde{M}}(x,1)) \ge D$ yields
     $$\|\widehat{A}^{[i]}(TM) \cap [M]\|_{\ell^1} \le C_m \left(\frac{|k_0|^{m/2} + 1}{D^m}\right)^{m-i+1} V_0^{m-i} V_1.$$
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_ma_yu_small_scale_index_simplicial.py`) + 20-theorem constructive Lean 4.36.0 proof (`MaYuSmallScaleIndexSimplicial.lean`, `0 Classical.choice`, `0 sorry`).
