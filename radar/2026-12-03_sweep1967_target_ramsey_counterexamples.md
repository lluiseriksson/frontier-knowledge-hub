# Sweep #1967 — Smallest Counterexamples for Target Ramsey Numbers (`arXiv:2612.02508`)

- **Date (UTC):** 2026-12-03T21:33:43Z
- **Contribution:** `#1911` (`contributions/2026-12-03_target_ramsey_counterexamples/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1990` / `LEM-2026-12-03-333315603`
- **Paper:** Naoki Yoshida, *Smallest Counterexamples for Target Ramsey Numbers* (`arXiv:2612.02508`, `math.CO`).
- **Verification:** Pure-stdlib zero-float exact Python (`21,241 ms`, `OVERALL: ALL PASS`, SHA-256 `f3c0b08565ad68c493ec887a5beac69ec3a0b9e7db68fba509228d043aac1708`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Key Contributions:**
  1. **NEW Sharpened Bounded-Degree Lower Bound (`T1`–`T7`):** Completed the square on `eq:capacity` at $r^* = \lfloor(2n+D^2-D)/(2(D^2+1))\rfloor$ to prove $4(D^2+1)m(m+1) \le (2D\cdot\mathrm{TR}(G)-(D-1))^2 + (D^2+1)(D^2-1)$, strictly beating Theorem 1.3 for ALL $D \ge 2, 4n > D^2+D+2$ (`113/380` pairs, `97.9%` exact-capacity match, `6/11` square grids $\Gamma_t$) and **automatically proving $\mathrm{TR}(\Gamma_3) \ge 14$** (resolving Remark 4.1!).
  2. **Independent Zero-Float Graph Audit (`T8`–`T20`):** Verified all `26` five-edge graphs, all `5` `(5,6)` graphs (4/4 non-bowtie contain banner), exact `5,540` copies of $T$ in $K_9 - 2K_2$, $\mathbb{Z}_3^2$ rook-graph complement isomorphism & $K_{2,3}$-freeness, Hall's 15-subset $\Gamma_3$ criterion, and exact incident-edge profile $k_r(\Gamma_3) = (0,4,6,9,12,12)$.
