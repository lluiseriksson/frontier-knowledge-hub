# Frontier Sweep #52 — Sharp Rank Thresholds ($r_{\min}(\mathrm{F}) = 6$ Exact, $r_{\min}(Z) \in \{5, 6\}$ Beating Rank 7), $166\times$ Rank-7 Compression, Exact $n_0 = 2$ Resolution of $\mathrm{F}_{\mathcal{M}_{97}^{\oplus n}}$, & Complete Pairwise Incomparability of $(Z, \mathrm{H}, \mathrm{F})$ (`arXiv:2611.37780v1`)

- **Date:** 2026-12-01
- **Sweep:** `#52` → Contribution `#60` / `OPP-2026-12-01-68`
- **Scout:** MSI (`192.168.8.116`, autonomous 24/7 `knowledge-scout`)
- **Primary Frontier Sources:**
  - T. Faustini & N. Nepal, *Deletion formulas for matroid invariants under convolution and inversion*, `arXiv:2611.37780v1` (Theorem 1.2, Prop. 4.1, Theorem 4.2, Remark 4.3).
  - G. Bérczi, B. Coron, C. Eur, & S. Li, `arXiv:2610.17135` (affine Klein $\mathcal{M}_q$ & packing $\mathcal{M}_q^{\mathrm{pk}}$, Cor. 4.11).

## Key Results Delivered

1. **Exact Sharp Minimum Rank $r_{\min}(\mathrm{F}) = 6$ for Right Augmented Chow $\mathrm{F}_\mathcal{M}(x)$:**
   - **Rank $\le 5$ ALWAYS strictly log-concave:** Proved completely elementarily (rank 4 via de Bruijn–Erdős $W_1 \le W_2$, zero Hodge theory; rank 5 via ONLY trivial incidence bounds $\alpha(24) \le W_2(W_4-1), \alpha(34) \le W_3(W_4-1), \alpha(23) \ge 3 W_3$, zero Top-Heavy and zero de Bruijn–Erdős!).
   - **Untruncated Rank-6 failure:** $\mathcal{M}_{769}^{\mathrm{pk}} \oplus \mathsf{U}_{2,2}$ and $\mathcal{M}_{787} \oplus \mathsf{U}_{2,2}$ break $\mathrm{F}$-log-concavity at degree 2 (while $Z$ and $\mathrm{H}$ remain log-concave!).
2. **Universal Rank-$\le 4$ Strict Log-Concavity of $Z_\mathcal{M}(x)$ & First-Ever Rank-6 Counterexamples to Proudfoot–Xu–Young Conjecture 6.5 (Beating Faustini–Nepal's Rank-7 Counterexample!):**
   - Rank 4 proved unconditionally ($z_1^2 - z_2 \ge W_3 + W_2$, $z_2^2 - z_1 z_3 \ge 4 W_3 + 4$).
   - **Rank 6 counterexamples:** Simple 3-coloop truncations $\operatorname{Tr}_6(\mathcal{M}_{241}^{\mathrm{pk}} \oplus \mathsf{U}_{3,3})$ and $\operatorname{Tr}_6(\mathcal{M}_{269} \oplus \mathsf{U}_{3,3})$, plus smaller-$q$ sharp-$n_{\min}$ witnesses $\operatorname{Tr}_6(\mathcal{M}_{181}^{\mathrm{pk}} \oplus \mathsf{U}_{3,81})$ and $\operatorname{Tr}_6(\mathcal{M}_{211} \oplus \mathsf{U}_{3,231})$.
3. **$166.4\times$ Rank-7 Compression & Sharp $n_0 = 2$ Resolution of Faustini–Nepal Theorem 4.2:**
   - $\operatorname{Tr}_7(\mathcal{M}_{27}^{\mathrm{pk}} \oplus \mathcal{M}_{27}^{\mathrm{pk}})$ ($1{,}064{,}396$ elts, $>166\times$ smaller) and $\operatorname{Tr}_7(\mathcal{M}_{31} \oplus \mathcal{M}_{31})$ ($1{,}848{,}004$ elts, $>95\times$ smaller) already break $Z$-log-concavity;
   - $\mathcal{M}_{97} \oplus \mathcal{M}_{97}$ (literally $n = 2$, rank 8!) already breaks $\mathrm{F}$-log-concavity, replacing *"for sufficiently large $n$"*.
4. **Complete Pairwise Logical Incomparability of $(Z, \mathrm{H}, \mathrm{F})$ (7 of 8 Boolean Truth-Table Rows Realized):**
   Explicit Lean-certified witnesses for `(T,T,T)`, `(F,T,T)`, `(F,T,F)`, `(F,F,F)`, `(T,F,F)`, `(T,F,T)` ($\mathcal{M}_{89}^{\mathrm{pk}} \oplus \mathcal{M}_{89}^{\mathrm{pk}}$), and `(T,T,F)` ($\mathcal{M}_{769}^{\mathrm{pk}} \oplus \mathsf{U}_{2,2}$).

## Verification Summary

- **Python Verifier:** `contributions/2026-12-01_matroid-z-and-right-chow-sharp-rank-thresholds-and-separations/src/verify_matroid_z_f_thresholds.py`
  - `AST_AUDIT: float_lits=0 float_calls=0 ast_Div=0 PASS`
  - `SHA256-16: a0aa2853b63d0061`, `OVERALL: ALL PASS`
- **Lean 4.36.0 Kernel:** `contributions/2026-12-01_matroid-z-and-right-chow-sharp-rank-thresholds-and-separations/lean/MatroidZFThresholds.lean`
  - 7/7 headline theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, 3 `[propext]`-only kernel-reduced certificates.
