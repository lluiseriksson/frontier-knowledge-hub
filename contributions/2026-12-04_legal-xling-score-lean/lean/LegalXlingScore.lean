/-!
# Cross-Lingual Legal-Classification Macro-vs-Majority Rank-Reversal Witness (arXiv:2612.00615)
Original paper: Yunsong Hong, Yiheng Yang, Pinyi Li,
*How Scoring Choices Affect Model Comparisons in Cross-Lingual Legal Document Classification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal metric-sensitivity theorem proving model A can strictly win on the majority class (`b1 < a1`) while model B strictly wins on macro sum (`a1 + a2 < b1 + b2`) whenever B's minority-language advantage exceeds A's majority edge (`a1 - b1 < b2 - a2`):
2. Zero-axiom `[]` `(90, 40, 75, 70)` legal-scoring kernel.
-/

theorem legal_xling_reversal (a1 a2 b1 b2 : Nat)
    (h1 : b1 < a1) (h2 : a2 < b2) (h3 : a1 - b1 < b2 - a2) :
    a1 + a2 < b1 + b2 := by
  omega

theorem legal_xling_kernel : 75 < 90 ∧ 90 + 40 < 75 + 70 := by
  exact ⟨by decide, by decide⟩

#print axioms legal_xling_reversal
#print axioms legal_xling_kernel
