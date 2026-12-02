# Sweep #427 — Self-Reverse Distance Magic Labelings of Tetravalent Graphs: Constructive Lean 4 Proofs of lemma:opposite-weights & cor:kernel-collision + Pure-Q Nullspace Obstructions (`arXiv:2612.00348`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Ksenija Rozman ([arXiv:2612.00348](https://arxiv.org/abs/2612.00348))
- **Contribution:** `contributions/2026-12-02_self-reverse-distance-magic-tetravalent-opposite-weights-and-kernel-collision-lean` (#410)
- **Verification:** Python `0/0/0` (`6185081abe5014a9`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves the orbit-halving `lemma:opposite-weights`, the kernel-collision obstruction `cor:kernel-collision`, the symmetric odd label zero-sum law `sum_{i=0}^{2k-1} (2i+1-2k) = 0`, and a ZERO-AXIOM SRDM certificate for wreath graphs `W(3), W(4), W(5), W(6), W(8)`.
  - **Exact Pure-`Q` SRDM & Nullspace Audit:** verifies explicit SRDM labelings on `W(3..8)`, `C_4 x C_4` (`16v`), and `C_3 [] C_6` (`18v`, `dim ker = 5`, `0` collisions), and certifies via pure-`Q` RREF that `C_5 [] C_5` (`ker = 0`) and `C_4 [] C_4` (`ker = 6`, `8` basis-wide collisions) are NOT distance magic.
