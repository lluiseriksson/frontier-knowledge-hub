# Sweep #495 — Essential Dimension of Simple Algebras in Characteristic p: Exact Char-2 Pfister Drop (3*2^{2n-4}), Exponent-2/4 Inversion & Corollary values Cert in Lean 4 (`arXiv:2612.02046`)

- **Date (UTC):** 2026-12-03T00:04:30Z
- **Original author(s):** Sanghoon Baek ([arXiv:2612.02046](https://arxiv.org/abs/2612.02046))
- **Contribution:** `contributions/2026-12-02_essential-dim-simple-algebras-char-p-drop-and-inversion-lean` (#478)
- **Verification:** Python `0/0/0` (`f75b2c7a39eb9d5e`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Char-2 Drop (`3*2^{2n-4}`), Strict Exponent-2/4 Inversion & Zero-Axiom `Corollary values` Cert (Lean 4 `5/5`, `0 Classical.choice`, `1` axiom-free):** proves `edP p n n = p^{2n-2}+1`, exact char-2 drop, strict inversion `ed_2(Alg(2^n,2)) < ed_2(Alg(2^n,4))` for ALL `n >= 2`, antitonicity outside `(2,1)`, and `ed_2(PGL(4))=5, ed_2(Alg(8,2))=8`.
  - **70-Triple Prime Grid & Quiver/Pairs Bound Audit (`0/0/0`):** audits `p in {2,3,5,7,11}`, `n = 2..5`, matching Proposition `quiver` upper bounds and Proposition `pairs` lower bounds.
