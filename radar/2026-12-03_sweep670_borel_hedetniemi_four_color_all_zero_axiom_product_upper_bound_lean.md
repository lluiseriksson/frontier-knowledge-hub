# Sweep #670 — Four-Color Counterexample to Hedetniemi's Conjecture for Borel Graphs: All-Zero-Axiom [] Lean 4 Universal Tensor-Product Upper Bound chi(G x H) <= min, Symmetry & Finite Benchmarks (`arXiv:2612.03444`)

- **Date (UTC):** 2026-12-03T04:38:59Z
- **Original author(s):** Jialiang He ([arXiv:2612.03444](https://arxiv.org/abs/2612.03444))
- **Contribution:** `contributions/2026-12-03_borel-hedetniemi-four-color-all-zero-axiom-product-upper-bound-lean` (#654)
- **Verification:** Python `0/0/0` (`426db17582e38965`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **ALL-ZERO-AXIOM `[]` Universal Tensor-Product Upper Bound `chi(G x H) <= min(chi(G), chi(H))` & Symmetry (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** proves projection pullback and `G x H ~= H x G` for arbitrary finite/infinite/Borel graphs with zero axioms.
  - **5-Product Exact Finite Tensor-Product Audit (`0/0/0`):** certifies `chi(K_3 x K_3) = chi(C_5 x K_3) = chi(K_4 x K_3) = 3`, `chi(C_4 x K_4) = 2`, and `chi(K_4 x K_4) = 4` (El-Zahar-Sauer contrast).
