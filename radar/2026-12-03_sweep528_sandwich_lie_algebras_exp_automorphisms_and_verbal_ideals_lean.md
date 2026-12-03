# Sweep #528 — Wilson Conjecture for Omega-Categorical Lie Algebras: 100% Zero-Axiom Lean 4 Characteristic-Free Proof of Lemma lm:verbalvectorspacesareideals via Sandwich Automorphisms (`arXiv:2612.00351`)

- **Date (UTC):** 2026-12-03T01:47:27Z
- **Original author(s):** Christian d'Elbée & Gunnar Traustason ([arXiv:2612.00351](https://arxiv.org/abs/2612.00351))
- **Contribution:** `contributions/2026-12-03_sandwich-lie-algebras-exp-automorphisms-and-verbal-ideals-lean` (#512)
- **Verification:** Python `0/0/0` (`ca77e367041698b1`), Lean 4.36.0 `2/2` (**2/2 ZERO AXIOMS `[]`**)
- **Key verified results:**
  - **100% Zero-Axiom (`2/2 []`) Characteristic-Free `lm:verbalvectorspacesareideals` (Lean 4):** constructs bijective sandwich automorphisms `φ_c(x) = x + [x,c]` (`φ_c^{-1} = φ_{-c}`, valid even in char 2!) and proves every `Aut(L)`-invariant subgroup is a two-sided ideal with `[]` axioms.
  - **27,390-Check Finite-Field Sandwich Lie Audit (`0/0/0`):** verifies Jacobi, bijectivity, and Lie-automorphism laws across `F_2, F_3, F_5`.
