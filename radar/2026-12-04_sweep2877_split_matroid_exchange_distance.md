# Sweep #2877 — Sharp Exchange Distance Bounds (`(3k-5)r`, `9k-18`, `4k-6`) & Exact Rank-Length Dichotomy for Split Matroid Basis Sequences (`arXiv:2612.05473`)

- **Date:** 2026-12-04
- **Paper:** Yuhang Bai and Shenggui Zhang, *Exchange distance of basis sequences in split matroids*, `arXiv:2612.05473` (`math.CO`)
- **Contribution:** [#2802 — `contributions/2026-12-04_split_matroid_exchange_distance/NOTE.md`](../contributions/2026-12-04_split_matroid_exchange_distance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2900` | **Lemma ID:** `LEM-2026-12-04-333315633`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`439 ms`, SHA-256 `1ef980a50337be03f012f860d81721e876c51acf2e857579f43034864a1b112f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Advances (Addressing Conclusion Open Problem 1)
1. **Sharpened First-Basis Reconfiguration ($q \le \min\{r, |A-B|+1\}$ for ALL $t \ge 1$):** Proves via `(H1)` that $1 \le r - r_{L_1} \le r - d$, ruling out detours at $d = r$ universally and ruling out ALL detours for $r \le 2$, plus minimal rank-3 witness (`n=6, d=2 -> q=3=r`).
2. **Sharp Uniform Matroid Bound ($(k-1)r$ vs Paper's $kr$):** Simple directed-cycle decomposition gives $\mathrm{dist}(\cX, \cY) \le \lfloor \frac{k-1}{k} S \rfloor \le (k-1)r$, plus universal cyclic-shift lower bound $\lceil \frac{2}{3} kr \rceil$ (exact at $k=3$: `2r`).
3. **Global Strict Improvement of Main Theorem 1:** Tightens $r + 3(k-2)(r+1)$ down to **$(3k-5)r$** (all split matroids), **$(3k-5)r - (2k-4)(r-r_0)$** (non-elementary), **$9k - 18$** (all rank-3; `9` vs `15` at $k=3$, `-40%`), and **$4k - 6$** (all rank-2 vs `9k-16`, `>2.25x` asymptotic gain).
4. **Complete Exact Rank-Length Dichotomy for Lemma 6 (`lem:three-exchanges`):** Proves `<= 2` exchanges ALWAYS for $(r=2, \text{all } t)$ and $(r=3, t=2)$, while certifying exact **`3`-exchange necessity** via two minimal explicit witnesses: `(r=3, t=3, n=6)` sparse paving matroid and simplex-discovered `(r=4, t=2, n=11)` 5-hyperedge split matroid!
