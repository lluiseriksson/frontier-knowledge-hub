# Sweep #1526 — Maximal Multipoint Seshadri Constants on Surfaces in $\mathbb{P}^3$ (`arXiv:2612.00688`)

- **Date (UTC):** 2026-12-03T20:36:10Z
- **Contribution:** `#1480` (`contributions/2026-12-03_seshadri_surfaces_p3/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1549` / `LEM-2026-12-03-333315596`
- **Paper:** Xiang-Zhi Cao, *Maximal multipoint Seshadri constants on very general surfaces in projective three-space* (`arXiv:2612.00688`, `math.AG`).
- **Verification:** Pure-stdlib zero-float exact Python (`53 ms`, `OVERALL: ALL PASS`, SHA-256 `e80bad60e6acf97af1eef7c210fc03efdae2271f52dbd723e8e57492d7e7c80a`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `3.28 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5` axiom-free `[]`).
- **Key Contributions:**
  1. **NEW Unified `Prop. 7.1` for ALL $d \ge 4$ (`T9`–`T11`):** Proved the explicit $\mathbb{P}(1,1,2)$ one-point cover works uniformly for BOTH even and odd $d \ge 4$ ($n_d(1,2)-1 \ge 2d \ge 8$), eliminating the Rollenske Theorem C dependency in Section 9 (verified via exact bivariate power series over $\mathbb{Q}[[x,u]]$ for $d=4..11$).
  2. **NEW Extended `Prop. 7.2` Tight Family on $\mathbb{P}(1,1,2)$ (`T12`–`T13`):** Proved $n_{2k}(1,2)-1 = k(k+2) = dr/2$ for all $d=2k \ge 6, r=k+2$, solving `(8,6)` and `(10,7)` with integer weights on $\mathbb{P}(1,1,2)$ and reducing truly $\mathbb{P}(1,2,3)$-dependent pairs from `5` to **only `3`** (`(7,6), (8,7), (9,7)`).
  3. **Complete Formal Audit & Universal Total Coverage (`T1`–`T8`, `T14`–`T20`):** Universally proved `Lem. 2.2` divisibility/volume invariance, `Lem. 3.2` fat-point collision ideal & rank, `Lem. 4.2` unique exponent collision, exact 7-gap classification (`T18`), universal total coverage for all $d \ge 4, r \ge 1$ (`T19`), and `Cor. 9.1` irrational nef rays (`T20`).
