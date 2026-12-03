# Frontier Radar — Sweep #1214: String Two-Point Function = Height Function on a Curve (`arXiv:2612.00727`)

- **Date:** 2026-12-03
- **Paper:** A. Dey, G. Herczeg, A. Huang, N. Jaramillo Torres, J. H. Swenberg, *String two-point function = height function on a curve* ([arXiv:2612.00727](https://arxiv.org/abs/2612.00727), `math-ph`/`math.AG`/`math.NT`)
- **Contribution:** `#1172` — [`contributions/2026-12-03_string_two_point_neron_height/NOTE.md`](../contributions/2026-12-03_string_two_point_neron_height/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1237` | **Ledger ID:** `LEM-2026-12-03-14810`
- **Running Total:** **3,440 / 3,440** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **Exact Closed-Form Tate-Cycle Green's Function (`T1`–`T5`):** Proved universally for ALL $N \ge 1$ that $g_{\mu_u}(i,j) = (6d^2 - 6Nd + N^2 - 1)/(12N) = (N/2)B_2(d/N) - 1/(12N)$ satisfies both Poisson equations, exact $\mu_u$-normalization $\sum_{d=0}^{N-1} G_N(d) = 0$, and $R_{\mathrm{eff}}(0,d) = d(N-d)/N$; verified `Prop. 2.10` across $C_3\dots C_{10}$, $\Theta_3$ (arbitrary measure `T6`), $K_4$ (`T7`, `[]`), genus-2 asymmetric, and good reduction (`Section 4`).
2. **Corrected `Remark 2.11` Measure & Effective-Resistance Invariance (`T11`–`T12`):** Formalized bilinear vanishing on arbitrary finite degree-zero lists + measure-invariance of $R_{\mathrm{eff}}$, verified across uniform, non-uniform, and signed measures ($\sum \mu = 1$).
3. **Explicit Finite-Cutoff Bulk Graph $\Gamma_3$ Poisson Audit (`Prop. 3.15`, `T14`–`T20`):** Verified `1,149 / 1,149` interior Poisson pairs across `Tate_C4` (`784`), `Theta_3` (`196`), and `Good_C0` (`169`); formalized all 4 cases of `Eq. (3.32)`, `Lem. 3.10` telescoping, `Lem. 3.13` constructive flux pigeonhole bound, `Thm. 3.17` $h = -N_0$ (Tate $C_4$: $h/\beta = -5/2 = -N_0/\beta$), and `Section 4` collapse.
4. **Manuscript Audit:** Flagged 3 minor non-breaking typos (missing $C(z,z)$ factor on line 667, missing `sm` superscript on line 690, missing `|...|` bars on LHS of line 1010).
5. **Verification:** Python `ALL PASS` (`105 ms`, SHA-256 `bc4c4d110e214d8ce5463f3b74f83f678369056da6144562ff35282584a19e99`) + Lean 4.36.0 `20/20` (`2.16 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1` axiom-free `[]`).
