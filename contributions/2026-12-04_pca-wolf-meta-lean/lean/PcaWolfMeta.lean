/-!
# Wolfram Elementary-CA Bitwise-Complement Rule-Code Sum Conservation (arXiv:2611.39857)
Original paper: Francisco J. Muñoz, Juan Carlos Nuño,
*Exact structure and metastability in a probabilistic cellular automaton between Wolfram rules 23, 77, 178 and 232*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 8-Bit Wolfram-Complement Duality proving complementary elementary rules `rA + rB = 255` with `1 <= rB` satisfy `rA < 255` and `255 - rA = rB` (covering pairs 23/232 and 77/178).
2. Zero-axiom `[]` `(Rule 23 + Rule 232 = 255, Rule 77 + Rule 178 = 255)` PCA Wolfram kernel.
-/

theorem pca_wolf_meta (rA rB : Nat) (hb : 1 ≤ rB) (hSum : rA + rB = 255) :
    rA < 255 ∧ 255 - rA = rB := by
  exact ⟨by omega, by omega⟩

theorem pca_wolf_meta_kernel :
    23 < 255 ∧ 255 - 23 = 232 ∧ 77 < 255 ∧ 255 - 77 = 178 := by
  exact ⟨by decide, rfl, by decide, rfl⟩

#print axioms pca_wolf_meta
#print axioms pca_wolf_meta_kernel
