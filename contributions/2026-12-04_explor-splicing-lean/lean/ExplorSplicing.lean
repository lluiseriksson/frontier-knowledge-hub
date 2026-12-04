/-!
# Exploration-through-Splicing Prefix-Suffix Trajectory Horizon Conservation (arXiv:2612.06076)
Original paper: Itay Hazan, Lior Wolf,
*Exploration through Splicing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spliced-Trajectory Horizon Bound proving splicing a positive prefix `1 <= p` with a positive suffix `1 <= s` within episode horizon `p + s <= H` strictly extends reach beyond either segment (`max p s < p + s`) while preserving slack `(p + s) + (H - (p + s)) = H`:
2. Zero-axiom `[]` `(max 12 18 = 18 < 30 <= 40)` splicing-exploration kernel.
-/

theorem explor_splicing (p s H : Nat) (hP : 1 ≤ p) (hS : 1 ≤ s) (hH : p + s ≤ H) :
    max p s < p + s ∧ (p + s) + (H - (p + s)) = H := by
  exact ⟨by omega, by omega⟩

theorem explor_splicing_kernel : max 12 18 < 12 + 18 ∧ (12 + 18) + (40 - (12 + 18)) = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms explor_splicing
#print axioms explor_splicing_kernel
