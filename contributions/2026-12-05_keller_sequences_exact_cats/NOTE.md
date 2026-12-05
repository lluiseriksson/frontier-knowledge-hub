# Keller Sequences of Exact `\infty`-Categories (arXiv:2609.01473)

- **Authors:** Yonatan Harpaz, Daniel Marlowe
- **Core Results:**
  - **Symmetric Bifibre Sequences in Exact `\infty`-Categories (`Proposition prop:verdier`):** Defines Keller inclusions and Keller projections as left- and right-special retract-closed extension-closed subcategories (`i` is a Keller inclusion iff `p` is a Keller projection with `(cdot)^{op}` invariance), proving their cofibres are computed by Dwyer-Kan localizations admitting left/right calculi of fractions and sent to Verdier sequences by `st: Exact -> Cat^{ex}`.
  - **Localisation Theorem for Algebraic `K`-Theory (`Theorem thm:localisation`):** Shows every Keller sequence `A -> C -> B` yields a fibre sequence `K(A) -> K(C) -> K(B)` directly via geometric realisations `C_{in}^A -> B^~ <- C_{pr}^A`.
  - **Resolution & Gillet-Waldhausen Theorem (`Corollary cor:resolution`):** Deduces `F(C) ~= F(st(C))` for any finitary Keller localising additive functor and characterizes algebraic `K`-theory as initial among Keller localising functors under `Sigma^infty (-)^~`.
- **Verification:** `verify_keller_sequences_exact_cats.py` + `KellerSequencesExactCats.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).