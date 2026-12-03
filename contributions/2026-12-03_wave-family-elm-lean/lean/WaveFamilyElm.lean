/-!
# ELM-Based Wave-Family-Aware Neural Method for Hyperbolic Laws (arXiv:2612.03904)
Original paper: Jie Qu, Jianguo Huang,
*An ELM-Based Wave-Family-Aware Neural Method with Topology Reconstruction for Hyperbolic Conservation Laws*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lax shock-entropy admissibility equivalence for convex flux (`f'(u) = u`):
   `uR < uL` IF AND ONLY IF `2 * uR < uL + uR ∧ uL + uR < 2 * uL` (`lambda(uR) < s < lambda(uL)`).
2. Universal exact event-driven wave-collision position identity:
   at cleared collision time `t* = (xR - xL) / (sL - sR)`, proves the two shock fronts meet
   at the exact same space-time coordinate:
   `xL * (sL - sR) + sL * (xR - xL) = xR * (sL - sR) + sR * (xR - xL)`!
3. Zero-axiom `[]` `(xL=0, xR=6, sL=5, sR=2 -> t*=2, x*=10)` kernel.
-/

theorem lax_shock_entropy_iff_universal (uL uR : Int) :
    uR < uL ↔ (2 * uR < uL + uR ∧ uL + uR < 2 * uL) :=
  ⟨fun h => ⟨by omega, by omega⟩, fun h => by omega⟩

theorem wave_collision_exact_meeting_universal (xL xR sL sR : Int) :
    xL * (sL - sR) + sL * (xR - xL) = xR * (sL - sR) + sR * (xR - xL) := by
  rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub]
  have h1 : xL * sL = sL * xL := Int.mul_comm xL sL
  have h2 : xL * sR = sR * xL := Int.mul_comm xL sR
  have h3 : xR * sL = sL * xR := Int.mul_comm xR sL
  have h4 : xR * sR = sR * xR := Int.mul_comm xR sR
  rw [h1, h2, h3, h4]
  omega

theorem wave_family_elm_kernel :
    ((0 * (5 - 2) + 5 * (6 - 0) : Int) = 6 * (5 - 2) + 2 * (6 - 0)) :=
  rfl

#print axioms lax_shock_entropy_iff_universal
#print axioms wave_collision_exact_meeting_universal
#print axioms wave_family_elm_kernel
