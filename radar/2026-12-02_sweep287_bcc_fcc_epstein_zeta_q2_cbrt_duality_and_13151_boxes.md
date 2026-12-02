# Sweep #287 — BCC and FCC as 3D Epstein Zeta Minimizers: Exact $\mathbb{Q}(2^{1/3})$ Duality, Hermite Reduction & Exact 13,151-Box Audit (`arXiv:2612.01679`)

- **Date (UTC):** 2026-12-02T09:28:58Z
- **Original authors:** Zhongpu Qiu, Xinyu Cheng, Hongxia Hao & Jiazhen Liu ([arXiv:2612.01679](https://arxiv.org/abs/2612.01679))
- **Contribution:** `contributions/2026-12-02_bcc-fcc-epstein-zeta-q2-cbrt-duality-hermite-bounds-and-13151-boxes` (#267)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 5fad4556bd709e77`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `2` axiom-free):**
  - Exact cubic-field $\mathbb{Q}(2^{1/3})$ verification of $\det Y_F=\det Y_B=1$, Lemma `lem:dualFB` ($Y_B^{-1}=W^T Y_F W$), Iwasawa centres $p_F, p_B$, `12/8` kissing numbers, and `48` signed-permutation isotropy (Lemma `lem:stat`).
  - Universal Lean proofs of Lemma `lem:reduced` / `eq:compact` Hermite bounds ($27d_1^3\le 64D^3$ and $2d_2^2<9d_1^2$), Ewald self-duality $D(3/4)=0$, and 3D shell count $(2k+1)^3-(2k-1)^3=24k^2+2$; plus independent pure-$\mathbb{Q}$ regeneration of the **exact `13,151` initial covering boxes** (`sec:roots`).
