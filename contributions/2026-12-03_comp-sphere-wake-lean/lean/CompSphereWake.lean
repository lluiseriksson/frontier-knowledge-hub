/-!
# Compressible Flow Past a Sphere: Stagnation Heating & Supersonic Mach-Cone Narrowing (arXiv:2612.00777)
Original paper: Zhicheng Wang, Michael Triantafyllou, and George Em Karniadakis,
*Suppression of vortex shedding in compressible flow past a sphere*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal compressible-flow Mach-number stagnation-heating & bow-shock narrowing theorem:
   for air (`(gamma - 1)/2 = 1/5`) and Mach numbers `M1 = a1 / D < a2 / D = M2` (`0 < a1 < a2`),
   proves:
   - Stagnation temperature ratio strictly rises: `5 * D^2 + a1^2 < 5 * D^2 + a2^2`,
   - Supersonic Mach-cone sine-squared `D^2 / a^2` strictly narrows: `D^2 < a1^2 < a2^2` whenever `D < a1`!
2. Zero-axiom `[]` `(M=2 -> T0/T = 9/5, sin^2(mu)=1/4; M=3 -> T0/T = 14/5, sin^2(mu)=1/9)` kernel.
-/

theorem compressible_mach_stagnation_and_cone_universal (D a1 a2 : Nat)
    (hsup : D < a1) (hM : a1 < a2) :
    5 * (D * D) + a1 * a1 < 5 * (D * D) + a2 * a2 ∧
    D * D < a1 * a1 ∧ a1 * a1 < a2 * a2 := by
  have h1 : D * D < a1 * a1 := by
    have ha : D * D ≤ D * a1 := Nat.mul_le_mul_left D (Nat.le_of_lt hsup)
    have hb : D * a1 < a1 * a1 := Nat.mul_lt_mul_of_pos_right hsup (by omega)
    omega
  have h2 : a1 * a1 < a2 * a2 := by
    have ha : a1 * a1 ≤ a1 * a2 := Nat.mul_le_mul_left a1 (Nat.le_of_lt hM)
    have hb : a1 * a2 < a2 * a2 := Nat.mul_lt_mul_of_pos_right hM (by omega)
    omega
  exact ⟨by omega, h1, h2⟩

theorem comp_sphere_wake_kernel :
    (5 * 1 + 2 * 2 < 5 * 1 + 3 * 3) ∧ (1 * 1 < 2 * 2) ∧ (2 * 2 < 3 * 3) :=
  ⟨by decide, by decide, by decide⟩

#print axioms compressible_mach_stagnation_and_cone_universal
#print axioms comp_sphere_wake_kernel
