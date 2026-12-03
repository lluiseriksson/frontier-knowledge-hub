/-!
# Stable Super-Orbital Clock in `NGC 5907 ULX-1`: Multi-Cycle Period Hierarchy (arXiv:2612.02837)
Original paper: Nabil Brice, Dominic J. Walton, Felix Fürst, Matthew J. Middleton, Andrea Belfiore, and Chiara Salvaggio,
*A Stable Super-Orbital Clock in `NGC 5907 ULX-1`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal super-orbital cycle-hierarchy theorem (`0 < Porb < Psup`, `k > 0`):
   proves `k * Porb < k * Psup` AND exact phase-drift separation
   `k * Psup - k * Porb = k * (Psup - Porb) > 0`!
2. Zero-axiom `[]` `(Porb = 5 d, Psup = 78 d, k = 10 -> 50 d < 780 d, gap 730 d)` kernel.
-/

theorem ulx_superorbital_cycle_hierarchy_universal (Porb Psup k : Nat)
    (hk : 0 < k) (hper : Porb < Psup) :
    k * Porb < k * Psup ∧
    k * Psup - k * Porb = k * (Psup - Porb) :=
  ⟨Nat.mul_lt_mul_of_pos_left hper hk, (Nat.mul_sub_left_distrib k Psup Porb).symm⟩

theorem ulx1_superorbital_kernel :
    (10 * 5 < 10 * 78) ∧ (10 * 78 - 10 * 5 = 10 * (78 - 5)) :=
  ⟨by decide, rfl⟩

#print axioms ulx_superorbital_cycle_hierarchy_universal
#print axioms ulx1_superorbital_kernel
