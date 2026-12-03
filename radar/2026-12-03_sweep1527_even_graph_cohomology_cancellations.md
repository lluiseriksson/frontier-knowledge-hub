# Sweep #1527 — More on Even Graph Cohomology Cancellations (`arXiv:2611.40176`)

- **Date (UTC):** 2026-12-03T20:43:23Z
- **Contribution:** `#1481` (`contributions/2026-12-03_even_graph_cohomology_cancellations/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1550` / `LEM-2026-12-03-333315597`
- **Paper:** Andrija Tomorad & Marko Živković, *More on even graph cohomology cancellations* (`arXiv:2611.40176`, `math.QA`/`math.CO`).
- **Verification:** Pure-stdlib zero-float exact signed graph-complex Python (`3,287 ms`, `OVERALL: ALL PASS`, SHA-256 `9c34252986450797b5e73d23ecd1c13e72c4dadfc8af1c019ca31efed94b3713`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `6` axiom-free `[]`) — **3,700 / 3,700 MILESTONE!**
- **Key Contributions:**
  1. **Full Exact Signed Graph-Complex Verification (`T1`–`T11`, `T17`, `T20`):** Built exact $\mathbb{S}_v \times \mathbb{S}_e \times \mathbb{S}_h$ co-invariant engine (`sgn_e`) verifying `Appendix B` page-2 cancellation $(\delta+\Delta)(G_2 - 4G_3) = G_1 - 4T$ and $\frac{1}{3!}[L_5,\Sigma_3] = \frac{5}{2}G_1 \sim 10T$, loop survival $L_n \ne 0 \iff n \equiv 1 \pmod 4$, Maurer–Cartan equation for $\Sigma$, `Lemma 6` intertwining, and `Cor. 6` conjugation.
  2. **NEW Explicit Universal Contracting Homotopy for `Prop. 5` (`T12`–`T16`):** Constructed $h(r_1, t) = (r_1 - 1, t)$ (if $r_1$ even) else $0$ and proved $dh + hd = \mathrm{id}$ universally in Lean (`T12`) + verified on all `1,004` multi-run words of length `2..9` + exact $\mathbb{Q}$-Betti numbers for all 4 endpoint complexes $E_{s_0,s_1}$.
  3. **7 Concrete Manuscript Errata Catalogued (`T18`–`T19`):** Missing $L_{17}$ (`0` instead of `1`) at `(b=0, d=17)` in `Table 1` (`line 852`) contradicting its own arrow `(3,15)->(11,16)`; missing `1/2` in `Eq. (17)` (`line 414`); "even pages" -> "odd pages" (`line 834`); `\otimes` -> `\oplus` (`lines 764, 769`); `line 495` index conflation; `lines 541, 543` typos; Appendix A "odd"->"even" & `line 956` `[\chi(L_3)]` -> `[[L_5,\Sigma_3]]`.
