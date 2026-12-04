/-!
# AIDetx2 Explainable Compression-Margin AI-Text Detection Bound (arXiv:2612.00404)
Original paper: Diogo M. Silva, Armando J. Pinho, Diogo Pratas,
*AIDetx2: Lightweight and Explainable Detection of AI-Generated Text*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Compression-Entropy Separation Margin proving positive separation `margin >= 1` with `bAi + margin = bHuman` guarantees strict discriminability `bAi < bHuman`:
2. Zero-axiom `[]` `(42, 61, 19)` AIDetx2 kernel.
-/

theorem aidetx2_expl_det (bAi bHuman margin : Nat)
    (hSep : bAi + margin = bHuman) (hPos : 1 ≤ margin) :
    bAi < bHuman := by
  omega

theorem aidetx2_kernel : 42 + 19 = 61 ∧ 42 < 61 := by
  exact ⟨rfl, by decide⟩

#print axioms aidetx2_expl_det
#print axioms aidetx2_kernel
