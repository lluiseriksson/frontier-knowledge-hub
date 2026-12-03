# Sweep #1969 — Wilf's Conjecture Revisited: Apéry-Set Criteria (`arXiv:2612.02495`)

- **Date (UTC):** 2026-12-03T21:46:42Z
- **Contribution:** `#1913` (`contributions/2026-12-03_wilf_apery_criteria/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1992` / `LEM-2026-12-03-333315605`
- **Paper:** Tapas Chatterjee, Sagar Mandal, Mohan, *Wilf's Conjecture Revisited: Apéry-Set Criteria and Further Sufficient Conditions* (`arXiv:2612.02495`, `math.NT` / `math.CO`).
- **Verification:** Pure-stdlib zero-float exact Dijkstra Apéry-set Python (`28 ms`, `OVERALL: ALL PASS`, SHA-256 `244ad5204342d04b5be48110642865c077165475f5f0f1ea2d832c68559f7364`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Key Contributions:**
  1. **NEW Sharpened Apéry-Set Criterion Strictly Strengthening `Theorem 1.4` (`T1`–`T5`):** Proved Case-1 residue-pigeonhole gain $d n_Q - R \ge d + y - a_1$ and unified both cases into $\Delta \ge Q(\rho d - a_1) + d((y-\rho+1)f_1 + 1 - \Phi(S)) + \min(y, d) - a_1$, reducing `eq:criterion-b` by $1$ whenever $a_1 - (\rho-1)d \le y$ (saving $\frac{\rho(\rho^2-2)}{\rho-2} > \rho^2$ from $A^*(\rho)$) with `5` concrete semigroup witnesses where `Theorem 1.4` fails and ours succeeds!
  2. **Complete Audit (`T6`–`T20`):** Proved $A^*(\rho) < A_{\mathrm{CN}}(\rho) < A_{\mathrm{MS}}(\rho)$ universally for all $\rho \ge 3$, verified all `9` rows of `Table 1`, computed exact Dijkstra invariants of `Example 1.8` ($d=60$, $F=1711$, $g=977$, $\Phi=5$, $\Delta=42388$), and flagged 3 minor LaTeX typos (`line 9`, `line 101`, `line 335`).
