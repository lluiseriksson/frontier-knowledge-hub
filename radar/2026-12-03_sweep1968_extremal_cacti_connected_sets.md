# Sweep #1968 — Extremal Cacti for the Number of Connected Sets (`arXiv:2612.02504`)

- **Date (UTC):** 2026-12-03T21:40:45Z
- **Contribution:** `#1912` (`contributions/2026-12-03_extremal_cacti_connected_sets/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1991` / `LEM-2026-12-03-333315604`
- **Paper:** Audace A. V. Dossou-Olory, Ahmed Alghafri, J. Léon Gnonlonfoun, *Extremal cacti for the number of connected sets* (`arXiv:2612.02504`, `math.CO`).
- **Verification:** Pure-stdlib zero-float exact bitmask & enumeration Python (`2,541 ms`, `OVERALL: ALL PASS`, SHA-256 `9b66d52f09c204031cf74e80c6402ce84361c81bf25a4911634231d2af3daa2c`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Key Contributions:**
  1. **RESOLVED Second-Largest Half of Open Problem 2 (`T2`–`T7`):** Proved that for all $n \ge 6, d \ge 1$, the unique second-largest value of $\mathrm{N}$ on $\mathcal{C}_{n,d}$ is $7 \cdot 2^{n-4} + n + d + 1$ attained uniquely by $B_4(n, d)$ (one $C_4$, $d-1$ triangles, $n-2d-2$ pendants) when $n \ge 2d + 2$, and $5 \cdot 2^{2d-3} + 3d + 6$ attained uniquely by $G_{T^2}(2d+1, d)$ (one $T^2$-chain + $d-2$ triangles) when $n = 2d + 1, d \ge 3$! Verified exhaustively over all `291` cacti ($n \le 8$) and all 2-cut-vertex $L-M-R$ configurations ($n = 6..21$).
  2. **Complete Audit (`T1`, `T8`–`T20`):** Verified all `54` entries of `Table 1`, `Remark 10` (`62/64/54`, `2031/2100/1848`, `29/27/2`), `Lemma 9` on all `2,046` chains ($m \le 10$), `Cor. 11`, `Prop. 13`, `Thm. 14` theta-graph formula, and `Remark 15` (`14, 26, 42, 73`).
