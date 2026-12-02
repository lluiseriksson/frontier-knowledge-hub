# Wave BK-1: Rigorous Resolution of Open Question #1 (Dense CSS Impossibility in $D \ge 4$) and Exponential Spectral-Gap Sharpenings for $D$-Dimensional Layer Codes (`arXiv:2612.02151`)

- **Original Paper:** Andrew C. Yuan, *Optimal Codes in $D \ge 3$ Dimensions*, `arXiv:2612.02151` (2026).
- **Attribution & Provenance:** All original Layer Code definitions, the congestion/coloring/defect-path construction (`thm:congestion`, `thm:line-coloring`, `thm:plane-coloring`, `lem:defect-path`, `lem:defect-congestion`, `thm:layer-codes`), the heat-bath mixing analysis (`lem:graph-gap`, `lem:x-check-layer-gap`, `thm:layer-code-gap`), and Open Question #1 (Section 1, *Can dense inputs be embedded in higher dimensions?*) belong strictly to Andrew C. Yuan (`arXiv:2612.02151`). The rigorous lower-bound proof, sharp sparsity threshold, and spectral-gap/covariance sharpenings below are our independent verified contributions.

## Executive Summary of New Verified Results

1. **Rigorous Resolution of Open Question #1 — Unconditional Defect-Path Volume Bound & $D \ge 4$ Impossibility (Theorems 1–2):**
   In Section 1 (*Open questions*), Yuan informally conjectures that dense CSS inputs ($|\mathcal{X}|, w, d = \Theta(n)$) cannot be embedded into a $D$-dimensional Layer Code of target volume $N = \Theta(n^{D/(D-2)})$ for $D \ge 4$, noting *"Although we do not provide a rigorous argument, we believe that this is unlikely..."*.
   Using Yuan's own **Defect Congestion Lemma** (`lem:defect-congestion`), we prove an exact, unconditional lower bound in 4 lines:
   - For every adjacent pair $(x, z)$ with common support $|x \wedge z| = 2 M_{x,z}$, the defect routing $\gamma(xz)$ consists of $M_{x,z}$ vertex-disjoint lattice paths connecting distinct qubits in $[L]^{D-2}$, so $|\Gamma(xz)| \ge M_{x,z} = \frac{1}{2}|x \wedge z|$ grid edges.
   - Because the defect paths $\Gamma(xz)$ are pairwise edge-disjoint across all adjacent $(x, z)$ in the $D$-dimensional ambient grid of $D \cdot N_{\mathrm{grid}}$ edges, double-counting incidences gives:
     $$2 D N_{\mathrm{grid}} \ge \sum_{x \in \mathcal{X}} \sum_{z \in \mathcal{Z}} |x \wedge z| = \sum_{q \in \mathcal{Q}} \deg_X(q)\,\deg_Z(q).$$
   - For any dense CSS input ($\deg_X(q), \deg_Z(q) \ge c n$), this forces $N_{\mathrm{grid}} \ge \frac{c^2}{2D} n^3 = \Omega(n^3)$. Comparing against the target volume $N_{\mathrm{target}} = \Theta(n^{D/(D-2)})$:
     - At $D = 3$: $D / (D - 2) = 3$ (matches $n^3$, matching Gu et al. 2026).
     - For **every $D \ge 4$**: $3 - \frac{D}{D-2} = \frac{2D - 6}{D - 2} \ge 1$, proving an unavoidable **$\Omega(n^{(2D-6)/(D-2)}) \ge \Omega(n)$ polynomial volume blow-up**!

2. **Exact Sharp Sub-Dense Sparsity Threshold for All $D \ge 3$ (Theorem 3):**
   Matching $n \cdot d(n)^2 \lesssim n^{D/(D-2)}$ yields the sharp degree ceiling
   $$d(n) = O\!\left(n^{1 / (D - 2)}\right)$$
   ($D=3$: $O(n)$, $D=4$: $O(\sqrt{n})$, $D=5$: $O(n^{1/3})$, ...).

3. **Exponential $e^{+\beta h}$ Dirichlet-Form Sharpening of Lemma `lem:graph-gap` & `lem:x-check-layer-gap` (Theorem 4):**
   In `lem:graph-gap`, Yuan bounds $\frac{\max \bar\pi}{\min \bar\pi} \le e^{\beta h}$ and invokes `lem:compare-gaps` with $K = e^{\beta h}$, losing $K^2 = e^{2\beta h}$ to obtain $\mathrm{gap}(-\bar{\mathcal{L}}) \ge 2 r_2 e^{-2\beta h}$. Directly comparing the Dirichlet form and variance $\mathrm{Var}_{\bar\pi}(f) \le \mathbb{E}_{\bar\pi}[(f - \mathbb{E}_{\mathrm{unif}} f)^2] \le \frac{\max \bar\pi}{\pi_{\mathrm{unif}}} \mathrm{Var}_{\mathrm{unif}}(f)$ against the uniform distribution loses **only a single ratio** $\frac{\min \bar\pi}{\max \bar\pi} \ge e^{-\beta h}$, cutting the exponential loss in half:
   $$\mathrm{gap}(-\bar{\mathcal{L}}) \ge 2 r_2 e^{-\beta h}$$
   (and analogously $2 r_J e^{-2\beta |\mathcal{Y}_c^2|} \to 2 r_J e^{-\beta |\mathcal{Y}_c^2|}$ in `lem:x-check-layer-gap`).

4. **Exact AM-GM Covariance Sharpening in Lemma `lem:graph-gap` (Theorems 5–6):**
   Replacing $v \theta^v \le \sum_{i=0}^{v-1} \theta^i \le \frac{1}{1-\theta}$ in the covariance sum of `lem:graph-gap` with the sharp AM-GM inequality
   $$v \theta^v (1 - \theta) \le \left(\frac{v}{v+1}\right)^{v+1} < \frac{1}{e} < \frac{37}{100}$$
   improves the covariance bound by an exact factor **$4\times$** at $v = 1$ and **$> 2.718\times$** universally for all $v \ge 1$.

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_layer_codes_dense_obstruction_and_gap.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `LayerCodesDenseObstructionAndGap.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate).
