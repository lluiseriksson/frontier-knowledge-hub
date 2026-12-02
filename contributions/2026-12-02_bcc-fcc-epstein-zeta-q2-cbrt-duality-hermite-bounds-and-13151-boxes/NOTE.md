# BCC and FCC as Minimizers of the 3D Epstein Zeta Function (`arXiv:2612.01679`): Exact $\mathbb{Q}(2^{1/3})$ Duality, Hermite Reduction, and Exact 13,151-Box Covering Certification

## Original Author Attribution & Provenance

- **Source paper:** Zhongpu Qiu, Xinyu Cheng, Hongxia Hao & Jiazhen Liu (Shanghai AI Laboratory & Fudan University), *"Body-centred cubic and face-centred cubic lattices as minimizers of the three-dimensional Epstein zeta function"*, [arXiv:2612.01679](https://arxiv.org/abs/2612.01679) (2026).
- **Original authors' core contributions (strictly credited to Qiu, Cheng, Hao & Liu):**
  - Proof of the Sarnak–Strömbergsson conjecture on the entire non-convergent range $0 < s \le 3/2$ (Theorem `thm:main`): BCC uniquely minimizes $E_L(s)$ for $0 < s < 3/4$, FCC uniquely minimizes for $3/4 < s < 3/2$ (and finite part at $s = 3/2$), and exactly BCC and FCC minimize at the self-dual point $s = 3/4$.
  - Positive Ewald functional $H_s(Y) = H_{3/2-s}(Y^{-1})$, certified transversal crossing slope $\frac{3}{5000} < D'(s) < \frac{9}{10000}$ (Proposition `prop:crossing`), uniform cusp exclusion (Proposition `prop:cusp`), and certified 13,151-initial-box / 76,535-leaf subdivision.

## Our Formally Verified Algebraic, Geometric & Covering Core (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Exact Cubic-Field $\mathbb{Q}(2^{1/3})$ Gram Duality & Iwasawa Centres (`fcc_bcc_exact_matrix_duality_and_eigenvalues`):**
   - Independently certified in exact $\mathbb{Q}(2^{1/3})$ arithmetic and Lean 4.36.0 that $\det Y_F = \det Y_B = 1$, $Y_B^{-1} = W^T Y_F W$ (Lemma `lem:dualFB`), $Q(p_F) = Y_F$ and $Q(p_B) = Y_B$ (`eq:centres`), exact kissing numbers (`12` for FCC, `8` for BCC), and exact 48 signed-permutation isotropy ($\sum v v^T = 8 I_3$, certifying Lemma `lem:stat` stationarity).
2. **Universal Hermite-Reduction, Ewald Self-Duality & 3D Shell-Count Proofs (`BCCFCCEpsteinZetaSharp.lean`):**
   - `hermite_reduction_universal_bounds`: universal Lean proof of Lemma `lem:reduced` and `eq:compact` ($4d_2 \ge 3d_1, 4d_3 \ge 3d_2 \implies 27 d_1^3 \le 64 D^3$, and $3d_1 > 2D \implies 2d_2^2 < 9d_1^2$, i.e. $y_1 > \sqrt{2}/3 > 47/100$).
   - `ewald_self_duality_exact_coexistence`: universal proof of $D(s) + D(3/2-s) = 0 \implies D(3/4) = 0$.
   - `cubic_shell_count_24k2_plus_2`: universal proof of $(2k+1)^3 - (2k-1)^3 = 24k^2 + 2$ underlying Proposition `prop:ewald` and Lemma `lem:tail`.
3. **Exact Independent Reproduction of the 13,151 Initial Covering Boxes (`verify_bcc_fcc_epstein_zeta_duality_cusp_sharp.py`):**
   - Re-executed the exact rational Section `sec:roots` subdivision algorithm (`5 x 11 x 5` intervals on `[0,1/2] x [0,1] x [0,1/2]` with `ceil_hundredth` outward rounding) with zero floats, independently reproducing the **exact** published count of **`13,151` initial covering boxes** (`Lemma lem:cover`) alongside exact spectral bounds (`g^3 = 1/16 > (3/8)^3 > (6/25)^3`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_bcc_fcc_epstein_zeta_duality_cusp_sharp.py`](src/verify_bcc_fcc_epstein_zeta_duality_cusp_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 5fad4556bd709e77`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/BCCFCCEpsteinZetaSharp.lean`](lean/BCCFCCEpsteinZetaSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
