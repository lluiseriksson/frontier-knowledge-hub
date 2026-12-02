# Sweep #316 — Symmetry-Sector Quantum Codes & Classical Systole: Resolution of Remark 70 via Universal Transvectant Recoupling Law (ell_0+1)/(3L) (Platonic Coincidence L=ell_0(ell_0+1)) & Exact Cyclotomic Klein Audit (`arXiv:2612.02314`)

- **Date (UTC):** 2026-12-02T12:58:33Z
- **Original author(s):** Jan Jakob ([arXiv:2612.02314](https://arxiv.org/abs/2612.02314))
- **Contribution:** `contributions/2026-12-02_symmetry-sector-codes-universal-1-over-3ell0-transvectant-recoupling-and-exact-klein-audit` (#297)
- **Verification:** Python `0/0/0` (`d3bf1de4feb0cd10`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Resolution of Appendix A Remark 70 — Universal Transvectant Identity & True Constant $\frac{\ell_0+1}{3L}$:** proves the group-independent binary-form identity $x((xy,h)_2,\partial_x g)_r - y((xy,h)_2,\partial_y g)_r + x((y^2,h)_2,\partial_y g)_r - y((x^2,h)_2,\partial_x g)_r = 2(r+1)(h,g)_{r+1}$, establishing $\mathrm{block}_{(x,x)} = \frac{\ell_0+1}{3L} F_h$ for ALL $L \ge \ell_0+1$.
  - **Platonic Coincidence IFF & Higher-Spin Disambiguation:** proves $\frac{\ell_0+1}{3L} = \frac{1}{3\ell_0} \iff L = \ell_0(\ell_0+1)$ (satisfied by all three exceptional codes $(2T,2,6), (2O,3,12), (2I,5,30)$!), and confirms at higher spin $(2T, \ell_0=2, L=12)$ that the true ratio is $\frac{1}{12} \ne \frac{1}{6}$.
  - **Exact Zero-Float Reproduction of All 6 Matrices, Exact Cyclotomic Klein Invariance & Axiom-Free Molien Uniqueness:** reproduced all 6 exact $2\times 2$ integer matrices of Corollary `cor:exceptional` & Proposition `prop:first`, replaced Remark 70's floating-point check with exact $\mathbb{Q}(i,\sqrt{2})$ and $\mathbb{Q}(\zeta_5)$ invariance proofs, and certified Proposition A.1 (`-j/3, (j+1)/3`) + Molien uniqueness (`L<=80`) in Lean 4.
