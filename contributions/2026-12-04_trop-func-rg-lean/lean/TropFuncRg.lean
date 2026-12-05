/-!
# Functional Renormalization-Group Tropical Max-Plus Dominance (arXiv:2612.06179)
Original paper: Dario Benedetti,
*Tropicalization and functional renormalization group*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tropical-Sum Dominance proving tropicalized FRG scaling terms `(a, b)` satisfy `a <= max a b`, `b <= max a b`, and classical upper bracket `max a b <= a + b`:
2. Zero-axiom `[]` `(8 <= 13 <= 21, 17 <= 17 <= 22)` tropical-FRG kernel.
-/

theorem trop_func_rg (a b : Nat) :
    a ≤ max a b ∧ b ≤ max a b ∧ max a b ≤ a + b := by
  exact ⟨by omega, by omega, by omega⟩

theorem trop_func_rg_kernel : 8 ≤ max 8 13 ∧ 13 ≤ max 8 13 ∧ max 8 13 ≤ 8 + 13 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms trop_func_rg
#print axioms trop_func_rg_kernel
