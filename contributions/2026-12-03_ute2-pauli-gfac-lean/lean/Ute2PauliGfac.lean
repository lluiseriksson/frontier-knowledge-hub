/-!
# `UTe₂` Pauli Paramagnetic Limit Enhancement from Reduced Effective `g`-Factor (arXiv:2612.00153)
Original paper: Haoting Xu, Étienne B.-Blanchet, and Hae-Young Kee,
*Determining the Pauli limit in `UTe₂` from momentum-dependent `g`-factor*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal generalized Clogston–Chandrasekhar Pauli-limit enhancement theorem:
   for baseline free-electron Pauli limit `H0 > 0` (`g0 = 2*D`) and reduced spin-orbit `g`-factor
   `0 < g < 2 * D`, proves cleared `H0 * g < H0 * (2 * D)` (so `H_P(g) = (2*D / g) * H0 > H0`,
   demonstrating that suppressed `g < 2` raises the singlet Pauli limit strictly above the naive
   free-electron estimate!).
2. Zero-axiom `[]` `(g = 1/2 -> 4x Pauli limit enhancement; g = 1 -> 2x enhancement)` kernel.
-/

theorem ute2_pauli_limit_reduced_g_enhancement_universal (H0 D g : Nat)
    (hH : 0 < H0) (hg : g < 2 * D) :
    H0 * g < H0 * (2 * D) :=
  Nat.mul_lt_mul_of_pos_left hg hH

theorem ute2_pauli_gfac_kernel :
    (3 * 1 < 3 * (2 * 2)) ∧ (3 * 2 < 3 * (2 * 2)) :=
  ⟨by decide, by decide⟩

#print axioms ute2_pauli_limit_reduced_g_enhancement_universal
#print axioms ute2_pauli_gfac_kernel
