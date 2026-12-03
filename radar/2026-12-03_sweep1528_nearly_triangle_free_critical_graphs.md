# Sweep #1528 — From Nearly Triangle-Free to Nearly Bipartite in Edge-Chromatic Critical Graphs (`arXiv:2611.40142`)

- **Date (UTC):** 2026-12-03T20:50:39Z
- **Contribution:** `#1482` (`contributions/2026-12-03_nearly_triangle_free_critical_graphs/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1551` / `LEM-2026-12-03-333315598`
- **Paper:** Xuli Qi & Chunhui Ge, *From Nearly Triangle-Free to Nearly Bipartite in Edge-Chromatic Critical Graphs* (`arXiv:2611.40142`, `math.CO`).
- **Verification:** Pure-stdlib zero-float exact Python (`29 ms`, `OVERALL: ALL PASS`, SHA-256 `c2874f111a968ddd7055edc76420982e1d96c6f1ce8ab2597d42ad0c832ba8ab`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `3` axiom-free `[]`).
- **Key Contributions:**
  1. **NEW Strict Strengthening & Exact Sharpness of `Lemma 2.9` (`T1`–`T5`):** Proved Condition (1) ($\delta(G) > z - 1$) is 100% redundant (Conditions 2 & 3 alone force bipartiteness), AND constructed two explicit triangle-free non-bipartite $C_5$-blow-ups proving exact tightness of BOTH remaining conditions: `G_11 = C_5[2,3,3,2,1]` (Cond. 2 tight `12=12`) and `G_13 = C_5[5,3,1,1,3]` (Cond. 3 tight `8=8`).
  2. **NEW Strict Strengthening of `Theorem 1.2` (`T9`–`T11`):** Proved the $H$-deficiency sum at $b \in N_G(a)$ is $\le 2 d_G(a) - 2$, weakening $2\Delta - 1 < h(h+1)$ to $\Delta - 1 + d_G(a) < h(h+1)$ (strictly sharper on `1,306` pairs for $4 \le \Delta \le 60$).
  3. **Complete Formal Audit & Sharp Threshold Census (`T6`–`T8`, `T12`–`T20`):** Verified `Theorems 1.1, 1.2, 1.4` & `Lemma 2.8`, and proved `Corollary 1.3` is vacuous for ALL $3 \le n \le 188$ (first non-vacuous at `n = 189`) vs `n = 21` for `Corollary 1.5` ($d_G(a)=2$).
