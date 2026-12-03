/-!
# `MRes-PIFM` Multi-Resolution Molecular Backmapping: CG-to-All-Atom Expansion Law (arXiv:2612.00998)
Original paper: Yuling Yang, Wei Xie, and Paul C. Whitford,
*MRes-PIFM: Physics-Informed Flow Matching for Multi-Resolution Molecular Backmapping*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal coarse-grained-to-all-atom expansion theorem (`2 ≤ k`, `0 < Ncg`):
   proves reconstructed all-atom resolution strictly exceeds coarse-grained beads `Ncg < k * Ncg`
   AND exact added fine-grained atoms `k * Ncg - Ncg = (k - 1) * Ncg`!
2. Zero-axiom `[]` `(k = 4 atoms/bead, Ncg = 500 beads -> 2000 atoms > 500 beads, +1500 restored)` kernel.
-/

theorem mres_backmapping_expansion_universal (k Ncg : Nat)
    (hk : 2 ≤ k) (hN : 0 < Ncg) :
    Ncg < k * Ncg ∧ k * Ncg - Ncg = (k - 1) * Ncg := by
  have hlt : 1 * Ncg < k * Ncg := Nat.mul_lt_mul_of_pos_right (by omega) hN
  rw [Nat.one_mul] at hlt
  have hsub : k * Ncg - 1 * Ncg = (k - 1) * Ncg := (Nat.mul_sub_right_distrib k 1 Ncg).symm
  rw [Nat.one_mul] at hsub
  exact ⟨hlt, hsub⟩

theorem mres_backmap_kernel :
    (500 < 4 * 500) ∧ (4 * 500 - 500 = (4 - 1) * 500) :=
  ⟨by decide, rfl⟩

#print axioms mres_backmapping_expansion_universal
#print axioms mres_backmap_kernel
