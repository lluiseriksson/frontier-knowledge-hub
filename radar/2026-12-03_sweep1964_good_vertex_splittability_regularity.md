# Sweep #1964 — Good-Vertex Splittability and Constraints for Regularity (`arXiv:2611.40114`)

- **Date (UTC):** 2026-12-03T21:06:18Z
- **Contribution:** `#1908` (`contributions/2026-12-03_good_vertex_splittability_regularity/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1987` / `LEM-2026-12-03-333315600`
- **Paper:** Hoài Đào & Ritika Nair, *Good-vertex splittability and constraints for regularity* (`arXiv:2611.40114`, `math.AC`/`math.CO`).
- **Verification:** Pure-stdlib zero-float exact Hochster-homology Python (`1,152 ms`, `OVERALL: ALL PASS`, SHA-256 `0ff653609a12159f6706caa37a9e98e417a3f6bd4008ea58a9f5b35e009a5045`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `2.34 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `6` axiom-free `[]`).
- **Key Contributions:**
  1. **COMPLETE POSITIVE RESOLUTION of Open `Question 3` (Part 1, `line 1063`, `T1`–`T4`):** Proved the exact sharp bound $\operatorname{reg}(I(G)) \le \max(2, \lfloor b(G)/2 \rfloor + 1)$ for all graphs with $b(G)$ bad vertices (recovering `Thm. 6.1` without Fröberg's Theorem; sharp for all $t \ge 4$ via $(t/2)K_2$ and $((t-5)/2)K_2 \sqcup C_5$; verified on all `202` non-isomorphic nonempty graphs on $n=2..6$).
  2. **COMPLETE NEGATIVE RESOLUTION of Open `Question 3` (Part 2, `line 1063`, `T6`–`T11`):** Constructed the infinite cross-polytope complement family $I_d$ ($d \ge 3$, $2d$ vars, $\binom{2d}{d} - 2^d$ gens) having **ZERO bad vertices** yet $\operatorname{reg}_{\mathbb{Q}}(I_d) = d + 1 > d$ (minimal witness $I_{\mathrm{oct}}$: 6 vars, 12 gens, 0 bad vertices, $\operatorname{reg}_{\mathbb{Q}} = 4$, proved axiom-free in `T6`–`T8`).
  3. **EXACT ERRATUM & REPAIR of `Theorem 6.4` / `Table 1` (`lines 770–1034`, `T12`–`T13`):** Proved the `32` proof configurations yield **`14`** non-isomorphic 6-vertex graphs while `Table 1` lists only **`13`**, omitting `M_14 = {(0,1),(1,2),(1,4),(2,4),(2,5),(3,5)}` (degs `[1,1,2,2,3,3]`, triangle `(1,2,4)` vs triangle-free `Cell 9`).
