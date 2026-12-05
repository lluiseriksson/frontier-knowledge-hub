# Short Proof of the Segal Conjecture for C_p via Amitsur THH Descent (arXiv:2610.39440)

- **Author:** Thomas Nikolaus (Münster)
- **Core Result:** Gives a self-contained proof of the generalized Segal conjecture (`thm:main`: `X -> (X^{⊗p})^{t C_p}` is a `p`-completion for every bounded below spectrum `X`, reduced by Nikolaus-Scholze to `X = F_p`) using only Bökstedt periodicity (`π_* THH(F_p) = F_p[u]`) and its cyclotomic Frobenius (`π_* THH(F_p)^{t C_p} = F_p[x^{±1}]`).
- **Key Mechanism:**
  - Models the Amitsur complex `A_•` of `F_p^{⊗p} -> THH(F_p)` geometrically by `C_p`-spaces `T_i` (`i + 1` circles glued at `p` roots of unity, equivalent to one base circle plus `i` free `C_p`-orbits of loops), isolating fixed monomials `∏ (u_j · σ u_j ... σ^{p-1} u_j)^{n_j}` whose Tate summands yield the `I_i`-adic completion `F_p[[z_1, ..., z_i]][x_0^{±1}]` (`Lemmas lem:tate-descent & prop:completion`).
  - Rewrites `C^•` as `R lim_n C_n^•` over `R_n = F_p[x^{± p^n}]`, where nonzero degree `2k` vanishes once `p^n > |k|`, collapsing the descent spectral sequence at `E_2^{0, 0} = F_p`.
- **Verification:** `verify_nikolaus_segal_conjecture_cp.py` + `NikolausSegalConjectureCp.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
