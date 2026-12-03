# Sweep #1970 — White's Conjecture, Larson's Defect & Sharp Gröbner Bounds (`arXiv:2612.02473`)

- **Date (UTC):** 2026-12-03T21:54:43Z
- **Contribution:** `#1914` (`contributions/2026-12-03_whites_conjecture_larson/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1993` / `LEM-2026-12-03-333315606`
- **Paper:** Eren Ercan, *White's conjecture, exchange defects and sharp Gröbner bounds for matroids* (`arXiv:2612.02473`, `math.CO` / `math.AC`).
- **Verification:** Pure-stdlib zero-float exact $\mathbb{F}_2$/BFS/Burnside/$\mathbb{Q}$-rank Python (`457 ms`, `OVERALL: ALL PASS`, SHA-256 `96ba9eb71dd3c8bf60c5bd06fd6d747e8e78a5c93e1a96664a81c4e02daff181`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Key Contributions:**
  1. **NEW 16x Sharpening & EXACT Burnside Count for Larson's $2^{64}$ Relaxations (`T1`–`T7`):** Proved all $2^{64}$ relaxations share Larson's `36` five-circuits $\mathcal{C}_5$ (directed 3-cycle $A \to C \to B \to A$ + even mate-flip rigidity), cutting $\operatorname{Aut}(\mathcal{C}_4)$ (`663,552`) by an exact factor of `16` to $\operatorname{Aut}(L) \cong S_4 \wr C_3$ (`41,472`), and computed the **EXACT** number of isomorphism classes via Burnside's lemma: **`444,925,423,658,816`** total (**`444,925,423,658,814`** proper nonrepresentable, over **16x** Ercan's lower bound `27,799,997,699,818`)!
  2. **Independent Full $\mathbb{F}_2$ & Toric Audit (`T8`–`T20`):** Independently reconstructed Larson's matroid (`14,848` bases, `5,568` pairs, `1,728` vs `3,840` BFS components, `64` circuit-hyperplanes, `2,304` exchanges all into `3,840`, 3-step cubic annihilation, $F_7$ & $F_7^-$ minors), verified the 20-column rank-12 normal quartic-defect configuration (`10` quadrics, disjoint deg-6 components of size `4`, 9-step deg-8 path $w^2 f \in K_C$), and proved the sharp grevlex Gröbner degree hierarchy universally in Lean 4.
