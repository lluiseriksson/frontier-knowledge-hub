# Sweep #2869 — Exact Part-Size Spectrum & Strengthened $\mathrm{UT}_n(q)$ Lower Bound for Extremal $3$-Noncrossing Partitions (`arXiv:2612.04923`)

- **Date:** 2026-12-04
- **Paper:** Ming Yean Lim, *Maximizing the sum of arcs and chains in $3$-noncrossing set partitions*, `arXiv:2612.04923` (`math.CO`)
- **Contribution:** [#2794 — `contributions/2026-12-04_noncrossing3_arcs_chains/NOTE.md`](../contributions/2026-12-04_noncrossing3_arcs_chains/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2892` | **Lemma ID:** `LEM-2026-12-04-333315625`
- **Verification:** Pure-stdlib zero-float Python verifier `OVERALL: ALL PASS` (`188 ms`, SHA-256 `7bcb73522de5cb483a4eb226b699a5b57935fce691f4bdc87a3dcb698bce9b53`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).

## Key Advances
1. **NEW Exact Part-Size Spectrum & $I_L \cap I_R$ Overlap Theorem (sharpening Remark 8.6):** Proves $\max(I_L) - \min(I_R) = \overline{N} - 1 \le 0$ inside the middle block $B_3$, showing that for **every even $n \ge 8$** every part of every extremal partition has size in $\{2, 4\}$ (max size strictly $4$, NOT $5$!), and for **every odd $n \ge 9$** all parts lie in $\{2, 4\}$ except one odd part of size $5$ iff $\overline{N} = +1$ and $\lambda_1, \lambda_5 \ge 1$ (exact counts $K_n^{(5)} = 3t-1, t, 3t+1$ for $n = 6t + 1, 3, 5$; verified on all `452` extremal partitions $n = 8..40$).
2. **Explicit Strengthening of Remark 9.3 & Exhaustive Bell Audit (`5,295` partitions, $n = 1..8$):** Gives the closed-form length-stratified $\mathrm{UT}_n(q)$ conjugacy-class lower bound strictly beating both eqs. (1) and (2) for all $q \ge 2, n \ge 8$, and exhaustively audits all $B_1 + \dots + B_8 = 5{,}295$ set partitions (confirming `5/8` sporadic $n=7$ extremals have $\ell_{\mathrm{even}}=1$).
