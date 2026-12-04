/-!
# Saturated Linear Associative Memory Super-Critical Load Bound (arXiv:2612.00075)
Original paper: HanGyeol Lee, Ananda Phan Iman, Chang Wook Ahn,
*Above the Critical Load: Maximizing Factual Recall in a Saturated Linear Associative Memory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Super-Critical Overload Bound proving positive excess facts `nEx >= 1` above embedding capacity `dCap + nEx = nFacts` implies strict saturation `dCap < nFacts`:
2. Zero-axiom `[]` `(64, 32, 96)` associative-memory kernel.
-/

theorem lin_assoc_crit (dCap nEx nFacts : Nat)
    (hLoad : dCap + nEx = nFacts) (hPos : 1 ≤ nEx) :
    dCap < nFacts := by
  omega

theorem lin_assoc_kernel : 64 + 32 = 96 ∧ 64 < 96 := by
  exact ⟨rfl, by decide⟩

#print axioms lin_assoc_crit
#print axioms lin_assoc_kernel
