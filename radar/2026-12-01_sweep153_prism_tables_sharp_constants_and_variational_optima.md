# Radar Sweep #153 — Prism Tables (`arXiv:2611.41810`)

- **Date:** 2026-12-01
- **Paper:** Moni Naor & Michael Sieradzki, *"Prism Tables: Improving Time-Memory Tradeoffs for Function Inversion"* (`arXiv:2611.41810`)
- **Contribution:** `contributions/2026-12-01_prism_tables_sharp_constants_and_variational_optima/` (Contrib #156, `OPP-2026-12-01-176`)
- **Key Verified Improvements:**
  1. **Second-Moment Coverage Tightening (`Lemma thm:pr y in table`):** Pure-algebraic 4-regime proof upgrades $\mathbb{E}[X^2]/\mathbb{E}[X]^2 \le 1 + \frac{204}{121} Nq$ for all $t \le N/6$ (asymptotically $1 + \frac{3}{2} Nq$ vs paper's $2Nq$), cutting table count $\ell$ by `25%` and $TM^2 \propto \ell^3$ by **`64/27 = 2.37×`**.
  2. **Summed Online Cost Collapse (`Lemma lem:prism-time`):** Exact block-averaged pre-merge walk ($\frac{3}{2}d$) + exact quadratic false-alarm sum $6\sum r(t-r) = t(t^2-1)$ slashes `7d` to **`1073/294 d < 3.65 d`** for all $t \ge 7$ (asymptotically $\frac{10}{3}d$, **`2.10×`** smaller; combined **`224/45 = 4.98×`** rigorous $TM^2$ reduction!).
  3. **Exact Variational Optima:** Rainbow heavy-table split $\alpha_A^* = 1/3$ beats `1/2` by **`32/27`**; Prism `(1/3,1/3,1/3)` & pairwise WC $\varepsilon^*=1/2$ certified globally optimal; basic Prism `50/50` split + Ribbon $\varepsilon \to 1^-$ beats `Sec 5` by **`> 1.54×`** at equal memory (`2\ln 2 = 1.386×` FPR gain).
  4. **Live $\mathbb{F}_{257}$ Verification:** Exact `127/171` 0-FN match, `36,499 → 16,445` evals (`2.21×`).
- **Verification:** `verify_prism_tables_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `569626555b4210a15654152e60ccc64fb5ee5f900d00dc723f291abc9dec8360`) + `PrismTablesSharp.lean` (`7/7` thms, `1/7` `[propext]`-only, `0 Classical.choice`, `2.37s`).
