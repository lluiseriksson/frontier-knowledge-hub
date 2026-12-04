# Sweep #5158 — Tight Bounds for Online TSP on the Half-Line (`arXiv:2612.05526`, Cycle #347)

- **Date:** 2026-12-04
- **Paper:** *Tight Bounds for Online TSP on the Half-Line*, `arXiv:2612.05526` (`cs.DS`)
- **Contribution:** [#5012 — `contributions/2026-12-04_online_tsp_halfline/NOTE.md`](../contributions/2026-12-04_online_tsp_halfline/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5183` | **Lemma ID:** `LEM-2026-12-04-333315707`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float Q(c) exact field + Taylor isolation + App D adversary + dual Farkas verifier OVERALL: ALL PASS (SHA-256 `b4c4ede31bf8df66d2979bf02dcbdb514fd54e05c5572b170837bcb240eb581b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Exact Number Field Q(c) & Root Isolation (`Thm thm:main`, `App app:lower`):** Built exact `Q[X]/(4X^4+3X^2-16X-12)` arithmetic, isolated `c approx 1.6588` to width `< 10^{-25}` (`81/49 < c < 7/4`), and verified exact field identities `eq:gap`, `gamma*b = 3/2`, `cw = b+1/2`, `alpha*f + kappa*lam = 1`, `eta`, and `R_0 = 1`.
2. **4-Request Adversary Extremal Bounds (`Sec sec:adversary`, `Lems lem:mid, lem:order`):** Verified `L_*(Y) = U_*(Y)`, early-visit margins exceeding `(0.1819, 0.1267, 0.1635)` at `h_-`, and late-visit extremal margins exceeding `(0.0089, 0.7597, 0.0119)` via exact shifted-Taylor rational interval bounds.
3. **Dual Farkas Certificates & Credit Elimination (`Tables tab:age, tab:fresh, tab:left`, `Lem lem:freecost`):** Independently checked exact zero-residual dual Farkas vectors `mu >= 0` in `Q(c)` for Direct `Table tab:fresh` (`O >= wR`) and all 4 cells of `Table tab:left`, plus `49T <= 81O` (`81/49 < c`).
