# Radar Sweep #149 — Cancellativity and Power Semigroups (`arXiv:2611.40845`)

- **Date:** 2026-12-01
- **Paper:** Lingxi Li, Salvatore Tringali, & Chen Wang, *"On cancellativity and power semigroups"* (`arXiv:2611.40845`)
- **Contribution:** `contributions/2026-12-01_power_semigroups_quadratic_finiteness_and_bornology/` (Contrib #154, `OPP-2026-12-01-172`)
- **Key Verified Improvements:**
  1. **Cardinality-Sharpened Deletion & Algebraic Finiteness Preservation:** Upgrades `lem:deletion` from $N \ge 3$ to $N_{\mathcal{D}}(A,BC) \ge |C|+1$ (finite) / $|C|$ (infinite) + non-commutative box $N_{\mathcal{D}}(A,A^2 C) \le 2^{5|C|}-1$ for $A=\{a,a^2,a^3\}$ (verified on $\mathbb{Z}$ and Heisenberg $H_3(\mathbb{Z})$), proving every isomorphism in `thm:singletons` preserves the entire finitary subsemigroup $\mathcal{P}_{\mathrm{fin}}$!
  2. **Optimal Quadratic ($A^2$) Singleton Characterization & $d$-Bonacci Law:** Slashes `prop:singletons` from cubic $A^3$ to minimal quadratic $N_{\mathcal{D}}(A,A^2) = N_{\mathcal{D}}(A,A^2 Y) = 2$ via $N(A_d, A_d^2) = 2^{d-2}$ at $d=3$ (eliminating `lem:two-solutions` and external preprint `[Liu-Tri-2026(a)]`), proves degree-1 impossibility on $(\mathbb{N}^+,+)$, and gives self-contained $d$-bonacci counts ($d=2,3,4$).
  3. **Rigidity & Parabolic Automorphisms of Example 2 ($\mathcal{B}_\ell(S)$):** Bornology equality criterion (non-Lipschitz $|x|$ vs $\lceil\sqrt{|x|}\rceil$), properness criterion $\mathcal{B}_\ell(S) \cong \mathcal{P}_{\mathrm{fin}}(S) \iff \ell$ proper (strict countable chain on $\mathbb{Z}^2$), and exact parabolic automorphism subgroup $P = \{\binom{\pm 1\ 0}{c\ \pm 1}\} \subsetneq \operatorname{GL}_2(\mathbb{Z})$.
  4. **Minimal Order-2 Boundary:** 0-axiom Lean 4 cert showing $R_2, L_2, Z_2$ all admit global automorphisms breaking singleton preservation.
- **Verification:** `verify_power_semigroups_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `9bb9378373ca2724dd555f6f19469fd9dd546e33f1855ab27adee018667694e5`) + `PowerSemigroupsSharp.lean` (`9/9` thms, `4/9` 0-axiom, `0 Classical.choice`, `6.32s`).
