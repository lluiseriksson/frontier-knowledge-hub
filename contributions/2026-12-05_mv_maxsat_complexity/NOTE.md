# Cycle #519 — Algorithmic Properties of the MaxSAT Problem in MV-Algebras (`arXiv:2611.35932`)

- **Paper:** *Algorithmic properties of the MaxSAT problem in MV-algebras* (`arXiv:2611.35932`)
- **Authors:** Zuzana Haniková (ICS CAS), Felip Manyà (IIIA-CSIC), Amanda Vidal (ICS CAS)
- **Target Theorems, Reductions & Tableau Procedures Audited:**
  1. **Convex $(\odot, \vee)$-Fragment vs. Concave Simple Clausal Form (`Sec. 3`, lines 358–490):**
     - Verified convexity & Boolean-coincidence (`Lemma 3.2–3.3`, `Theorem 3.4`): `Boolean-MaxSAT-OPT == MaxSAT-OPT` on clauses, making `2-SAT` in $\Po$ while `2-MaxSAT-DEC` stays $\NP$-hard in $[0,1]_\mathrm{L}$.
     - Verified the contrasting concave formula $2x \wedge 2(\neg x)$ (`line 486`): evaluates to $0$ on all Boolean assignments $\{0,1\}$ while hitting $1$ at $x = 1/2$.
  2. **Canonical Reduction `MaxSAT-DEC -> SAT` & $\FPNP[O(\log m)]$ Completeness (`Sec. 4`, lines 493–664):**
     - Verified implicit rational definition $\rho_{1/k} \coloneqq y \leftrightarrow \neg((k-1)y)$ (`line 509`): over dense rational grids in $[0,1]$, $\rho_{1/k}$ evaluates to $1$ iff $y = 1/k$.
     - Audited the reduction formula set $\{\rho_{1/k}\} \cup \Phi_k \cup \{\bigoplus_{i=1}^m y_{i,k}\}$ (`Theorem 4.1`) across partially-satisfiable fractional instances where unsatisfied $\varphi_i$ take intermediate values in $(0, 1)$, and checked binary-search query count $\lceil \log_2 m \rceil$ giving $\FPNP[O(\log m)]$-completeness under Krentel's metric reductions (`Theorem 4.5`).
  3. **Finite-Chain Reductions & Cardinality Encodings (`Sec. 5`, lines 667–817):**
     - Verified the Boolean hard-constraint encoding $HC$ (`Lemma 5.2`, `Lemma 5.3`), `MaxSAT-DEC_N -> Boolean-SAT` (`Lemma 5.4` via Sinz's sequential counter), and `MaxSAT-OPT_N -> Boolean-Partial-MaxSAT` (`Lemma 5.5`) across $MV_2, MV_3$, and $HC$ size polynomial bound $3l(S)N + 5l(S)N^2$.
  4. **Tseitin–Linearized Tableaux $\mathrm{T}\mathrm{L}_{\mathrm{SAT}}$ & $\mathrm{T}\mathrm{L}_{\mathrm{MaxSAT}}$ (`Sec. 6`, lines 820–1346):**
     - Exhaustively verified branch invariant (`Lemma 6.2`) and Hähnle–Hájek binary MIP linearization (`Lemma 6.5`: $\exists y \in \{0,1\}$ enforcing constraints (i)–(v)) across all $343$ triples of $MV_6^3$, branch size bound (`Lemma 6.4`: $\le 2^{l(\varphi)}$ branches, $\le 4l(\varphi)+1$ constraints), and explicit evaluation of Example 1 (`8` subformulas) and Example 2 (`6` subformulas, `4` target constraints, exact optimum `3`).

## Source Inspection (`main.tex`, `1,375` lines)
- **Line 724 (`Lemma 5.2 / prop:HCboolsat`) — two bugs in statement:**
  1. `"there is a unique integer $1 \leq i_\varphi \leq N$"`: should read **`0 \leq i_\varphi \leq N$`** (`0` is in the domain `{0,...,N}`, cf. `lines 688, 697`, and is required whenever $e^*(\varphi) = 0$).
  2. Subscript typo `$e(x_{\varphi_i, i_\varphi}) = 1$` should be `$e(x_{\varphi, i_\varphi}) = 1$`.
- **Line 543 (`Theorem 4.1 / thm_maxsat_sat` proof):** Missing `= 1` in `"necessarily $v((\phi_j \leftrightarrow k\, y_{j,k}))$ for each such $j$"`, and `"fact that $y_{j,k} = 1/k$"` should read `"$v(y_{j,k}) = 1/k$"`.
- **Line 737 (`Lemma 5.2` proof):** Wrong formula subscript `$e(\neg x_{\psi, i_\chi}) = 0$` instead of `$e(\neg x_{\chi, i_\chi}) = 0$`, and `$e(\psi \oplus \chi)$` instead of `$e^*(\psi \oplus \chi)$`.
- **Lines 750, 752 (`Lemma 5.3` proof):** Line 750 writes `$h(\neg \varphi) = 1 - h(\varphi)$` instead of `$\psi$`; line 752 has an unmatched `)` after `$h'(\neg x_{\chi, i}) = 0$`.
- **Line 486:** Writes `$2x \wedge 2(-x)$` (with arithmetic `-x` instead of Łukasiewicz negation `\neg x`).
- **Lines 182, 1226, 1264:** Minor typos (`Lemmma` on line 182; `step \ref{tree_step_5}` inside `Step 9` of $\mathrm{T}\mathrm{L}_{\mathrm{MaxSAT}}$ on line 1226 instead of `\ref{tree_step_max_7}`; `Example 2` root on line 1264 displaying equalities `z_i = 1` instead of inequalities `z_i \ge 1`).

## Verification Artifacts
- Pure-stdlib zero-float MV-algebra, $\rho_{1/k}$, Sinz counter, $HC$ reduction & tableau MIP audit: [verify_mv_maxsat_complexity.py](verify_mv_maxsat_complexity.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [MVMaxSATComplexity.lean](MVMaxSATComplexity.lean)
