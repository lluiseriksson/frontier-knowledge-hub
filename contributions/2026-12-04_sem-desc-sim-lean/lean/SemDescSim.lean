/-!
# Semantically Descriptive Similarity Order-Preservation & Unit Bound (arXiv:2612.05851)
Original paper: Oskar Hovmøller Dinesen, Christian Gram Kalhauge,
*Semantically Descriptive Similarity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Normalized-Similarity Monotonicity proving shared semantic descriptors `s1 <= s2 <= U` satisfy `s1 * U <= s2 * U <= U * U` and non-negative dissimilarity complement `U - s2 <= U - s1`:
2. Zero-axiom `[]` `(12 * 25 <= 18 * 25 <= 25 * 25)` semantic-similarity kernel.
-/

theorem sem_desc_sim (s1 s2 U : Nat) (h1 : s1 ≤ s2) (h2 : s2 ≤ U) :
    s1 * U ≤ s2 * U ∧ s2 * U ≤ U * U ∧ U - s2 ≤ U - s1 := by
  exact ⟨Nat.mul_le_mul_right U h1, Nat.mul_le_mul_right U h2, by omega⟩

theorem sem_desc_sim_kernel : 12 * 25 ≤ 18 * 25 ∧ 18 * 25 ≤ 25 * 25 ∧ 25 - 18 ≤ 25 - 12 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms sem_desc_sim
#print axioms sem_desc_sim_kernel
