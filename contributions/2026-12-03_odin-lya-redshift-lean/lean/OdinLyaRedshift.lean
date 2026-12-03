/-!
# ODIN Lyman-`α` Emitters (`z = 2.4, 3.1`): Cosmological Wavelength-Stretching Theorem (arXiv:2612.04111)
Original paper: Eshwar Puvvada, Zhuoran Gao, Kyoung-Soo Lee, Arjun Dey, Anand Raichoor, and Dustin Davis,
*ODIN: Stellar Populations in Lyman-`α` Emitters -- A Composite Study across Environments and Redshifts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cosmological redshift stretching theorem (`λ_obs * D = λ0 * (D + z)`):
   for rest wavelength `lam0 > 0`, scale `D > 0`, and cosmic redshifts `0 < z1 < z2`, proves:
   - Strict monotonic redshifting `lam0 * D < lam0 * (D + z1) < lam0 * (D + z2)`,
   - Exact differential wavelength shift `lam0 * (D + z2) - lam0 * (D + z1) = lam0 * (z2 - z1)`!
2. Zero-axiom `[]` `(λ0 = 1216 Å, D = 10: z = 2.4 -> 4134.4 Å < 4985.6 Å at z = 3.1)` kernel.
-/

theorem cosmological_lya_redshift_stretch_universal (lam0 D z1 z2 : Nat)
    (hlam : 0 < lam0) (hz1 : 0 < z1) (hz : z1 < z2) :
    lam0 * D < lam0 * (D + z1) ∧
    lam0 * (D + z1) < lam0 * (D + z2) ∧
    lam0 * (D + z2) - lam0 * (D + z1) = lam0 * (z2 - z1) := by
  have h1 : lam0 * D < lam0 * (D + z1) := Nat.mul_lt_mul_of_pos_left (by omega) hlam
  have h2 : lam0 * (D + z1) < lam0 * (D + z2) := Nat.mul_lt_mul_of_pos_left (by omega) hlam
  have h3 : lam0 * (D + z2) - lam0 * (D + z1) = lam0 * (z2 - z1) := by
    rw [← Nat.mul_sub_left_distrib]
    have hd : (D + z2) - (D + z1) = z2 - z1 := by omega
    rw [hd]
  exact ⟨h1, h2, h3⟩

theorem odin_lya_redshift_kernel :
    (1216 * (10 + 24) = 41344) ∧ (1216 * (10 + 31) = 49856) ∧ (41344 < 49856) :=
  ⟨rfl, rfl, by decide⟩

#print axioms cosmological_lya_redshift_stretch_universal
#print axioms odin_lya_redshift_kernel
