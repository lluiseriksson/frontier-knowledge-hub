# Sweep #4682 — Guillotine Cuts for Rectangle Packings and Independent Sets (`arXiv:2612.06102`, Cycle #308)

- **Date:** 2026-12-04
- **Authors & Paper:** Rishikesh Gajjala, Rajiv Raman, Saurabh Ray, *Guillotine Cuts for Rectangle Packings and Independent Sets*, `arXiv:2612.06102` (`cs.CG` / `math.CO`)
- **Contribution:** [#4580 — `contributions/2026-12-04_guillotine_cuts_rectangle_packings/NOTE.md`](../contributions/2026-12-04_guillotine_cuts_rectangle_packings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4705` | **Lemma ID:** `LEM-2026-12-04-333315668`
- **Verification:** Clean pass audit — pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`60130 ms`, SHA-256 `e3adb3e0dcc652fa2d99ea7b4646a47e20c0987a52eb199250afde2d7b3526ea`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Exact DP Benchmarks & Normalization (`T1`, `T15`):** Verified end-before-start coordinate ranking preserves interior disjointness and cut separability; computed exact guillotine optima `g(F) = 23` on the paper's seed-194 23-rectangle packing, `g = 3` on the 4-pinwheel, and tight `g(F_1) = 7 <= 7` on the explicit `n_1 = 9` (`Lemma l:step`) construction.
2. **Tight $\Theta(n / \log^* n)$ Bounds (`T2`–`T14`):** Certified initialization ($\alpha = 1/192$, `3u >= n+1`, majority chain-pair `4*(top/2)+2 >= b`), shallow tiling sampling `(1-q)/(1-q/2) <= exp(-q/2)` and `(1+t)^2*exp(-t/4) < 12`, `Lemma l:round` split counting (`v+1 <= u+b`), `th:lower` quadrupling & $k_{i+2} \ge e^{k_i}$ ($K \ge 81$), `l:interval` prefix telescoping, and `th:upper` iterated-log step (`r_{t+1} >= r_t + 1/4`, `24*n*e^(2n) <= e^(8n)`, `log*_e(8) = 2`).
3. **$(2+\varepsilon)$-Approximation, Cubic Leaf Capacity & Weighted Rounding (`T16`–`T20`):** Verified `(1-eta)^2/2 = 1/(2+eps)`, uniform small-$L$ leaf budget exponent $L^9 \eta^{-9} \le L^{17} \eta^{-1}$, geometric path-charge sum $< 3/k$, cubic leaf budget $k = O((1+\log n)^3 \eta^{-3})$, and weighted rounding factors $\frac{1-\gamma}{a+\varepsilon/2} \ge \frac{1}{a+\varepsilon}$ ($a \in \{1, 2\}$).
