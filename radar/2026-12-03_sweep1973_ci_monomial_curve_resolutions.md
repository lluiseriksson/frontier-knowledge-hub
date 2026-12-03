# Sweep #1973 — arXiv:2611.40032: Complete Intersection Monomial Curves, Question 2.7 Resolution & General-r Resolutions

- **Source:** Feza Arslan & Ozgur Ince, *Complete intersection monomial curves and free resolutions*, `arXiv:2611.40032` (`math.AC`).
- **Contribution:** `contributions/2026-12-03_ci_monomial_curve_resolutions/` (Contrib `#1917`, `OPP-2026-12-03-1996`, `LEM-2026-12-03-333315609`).
- **Key Breakthroughs Beyond Paper:**
  1. **NEW Complete Affirmative Resolution of Question 2.7 (ALL $l \ge 2$) & All-Dimension Theorem 2.9:** Proved in 10 lines via multiplicity preservation $m(S) = q n_1 < p$ and unmixedness of 1-dim CM rings (no Grobner basis or $p \notin \operatorname{Ap}(S_1)$ needed!), verified across `1,742` nice gluings with $p \in \operatorname{Ap}(S_1)$ (`166` distinct 3-gen $S_1$, `0` counterexamples).
  2. **NEW General-$r$ Minimal Free Resolution Theorem (ALL $r \ge 1$):** Generalized Theorem 3.1 from $\langle 8,27 \rangle$ ($r=6$) to all $r \ge 1$ with Betti sequence $(1, r+4, 3r+5, 3r+2, r)$ = Koszul tensor $(1, r+3, 2r+2, r) \otimes (1, 1)$ and closed-form coprime Buchsbaum-Eisenbud minors (verified symbolically over $\mathbb{Z}[y_1,x_1,x_2,x_3]$ for $r=1..8$ + all 9 Theorem 3.1 minors).
  3. **Rigor Erratum in Remark 2.5 + Exact Finite CM Bound:** Literal printed $\alpha/\gamma$-rectangular definitions omit the CM order condition, admitting Remark 2.4's own non-CM $\langle 6,7,15 \rangle$ (fails CM at $s=15, k=1$: $\operatorname{ord}(21)=3 \ne 2$); proved exact finite CM bound $k \le \lfloor \max\operatorname{Ap}(S)/(n_2-n_1) \rfloor$.
- **Verification:** Python `ALL PASS` (`4,512 ms`, SHA-256 `750be061188c3cbf...`) + Lean 4.36.0 `20/20` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `7` axiom-free).
