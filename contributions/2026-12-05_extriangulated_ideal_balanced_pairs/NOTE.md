# Ideal Balanced Pairs & Complete Ideal Cotorsion Triples in `n`-Exangulated Categories (arXiv:2610.28657)

- **Authors:** Peiyu Zhang, Zhuolin Zheng, Li Wang, Dajun Liu
- **Core Results:**
  - **Cotorsion Triples Induce Ideal Balanced Pairs (`Thm Th0`, `Thm Th2`):** Shows that in an `n`-exangulated category with enough projectives and injectives, a complete ideal cotorsion triple `(I, K, J)` with resolving-coresolving object ideal `K` induces an ideal balanced pair `(I, J)`, and establishes the converse under extension-closure and compatibility (`I^perp cap I subset ^perp J`, `^perp J cap J subset I^perp`).
  - **Characterizations & Additive Subfunctor Correspondence (`Prop BP1`, `Thm Th1`, `Sec 4`):** Proves `(I, J)` is an ideal balanced pair iff `E_I = E^J`, uniquely determining each half from the other, and iff there exists an additive subfunctor `F` with enough projective and injective morphisms such that `I = F-proj` and `J = F-inj`.
- **Verification:** `verify_extriangulated_ideal_balanced_pairs.py` + `ExtriangulatedIdealBalancedPairs.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
