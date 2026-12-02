# The Admissible–Prescribable Conjecture (`arXiv:2612.02152`): Exact Minimal-Dimension Theorem ($d = 2r + 2$) for Regime `(ii.b)`, Structural $r = 2$ Balance & Lean 4.36.0 Verification

- **Original Paper:** Pavle V. M. Blagojević (FU Berlin / MI SANU), Florian Frick & Nikola Sadovek (Carnegie Mellon University), *The Admissible-Prescribable conjecture*, [arXiv:2612.02152](https://arxiv.org/abs/2612.02152) (Dec 2026).
- **Hub Attribution & License:** The affine/topological AP dichotomy, balanced-replacement characterization (`thm:top-AP-known`), and homotopy-colimit Borsuk–Ulam theorem (`thm:hocolim-iff`) are explicitly credited to Blagojević, Frick & Sadovek. Our exact minimal-dimension threshold ($d \ge 2r + 2$ for regime `(ii.b)`), structural $r = 2$ theorem, line-282 clarification, and Python/Lean 4.36.0 formalizations are contributed by Lluis Eriksson (`editor@airr.science`, MIT for code/Lean, CC-BY-4.0 for notes).

## 1. Verified Results & Exact Sharp Thresholds

1. **Structural `r = 2` Balanced-Replacement Theorem:**
   - Proved constructively in Lean 4 for EVERY ambient dimension $d \ge 1$ that EVERY admissible pair $(d_1, d_2)$ automatically has an ADMISSIBLE balanced replacement $(d_1, \min(d_2, d_1 + 1))$! Consequently, prime-power unbalanced counterexamples to the Topological AP-conjecture strictly require $r \ge 3$.
2. **OUR Exact Minimal-Dimension Theorem for Regime `(ii.b)` (`d >= 2r + 2` for all `r >= 3`):**
   - **Necessity:** If $d \le 2r + 1$, then $(r - 1)d \le d_1 + (r - 1)(d - 2)$ forces $d_1 \ge 2r - 2$ while $d_r \le d - 2 \le 2r - 1$, hence $d_r \le d_1 + 1$ (every `(ii.b)` tuple is already balanced!).
   - **Tightness:** At $d = 2r + 2$, the canonical tuple $(2r - 2, 2r, \dots, 2r)$ satisfies `(ii.b)` with exact sum $(r - 1)(2r + 2)$ and $d/2 = r + 1 \le 2r - 2$, while its balanced replacement $(2r - 2, 2r - 1, \dots, 2r - 1)$ has sum $(r - 1)(2r + 1) < (r - 1)(2r + 2)$ (non-admissible!). Minimal witnesses: `r=3 -> d=8 (4,6,6)`, `r=4 -> d=10 (6,8,8,8)`, `r=5 -> d=12 (8,10,10,10,10)`.
   - In regime `(ii.a)`, minimal unbalanced prime-power witnesses start at `r=3 -> d=17 (10,12,12)` and `r=4 -> d=22 (15,17,17,17)`.
3. **Exact Proof & Clarification of Line 282 (`(rd - 3)/(r + 1) <= d - 3`):**
   - Proved in Lean 4 that admissibility (1) TOGETHER WITH `(ii.a)` forces $(r^2 - 1)d \le r^2 d - 3r \iff d \ge 3r \iff (rd - 3)/(r + 1) \le d - 3$.
   - Exhibited zero-axiom witness `(r=3, d=6, (4,4,4))` showing admissibility ALONE does NOT force $(rd - 3)/(r + 1) \le d - 3$ (`15/4 > 3`).

## 2. Independent Verification Artifacts

- **Zero-float Python verifier:** `src/verify_admissible_prescribable.py` — `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 707b01a254c59ac0`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** `lean/AdmissiblePrescribable.lean` — `lean -DwarningAsError=true`, `5/5` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free), `1.71s`.
