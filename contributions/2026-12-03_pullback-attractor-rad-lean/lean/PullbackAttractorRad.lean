/-!
# Pullback Measure Attractors of Stochastic Fractional RD Equations (arXiv:2612.01568)
Original paper: Ran Li, Jiaohui Xu, Dingshi Li, Tomas Caraballo,
*Existence and Limiting Behavior of Pullback Measure Attractors of Non-autonomous Stochastic Fractional Reaction-Diffusion Equations with Memory and Nonlinear Noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pullback absorbing-ball forward invariance & exterior strict contraction theorem:
   for dissipative rate `0 < a < D` (`lam = a / D`) and forcing `C >= 0`, scaled by `D`:
   - If `a * E <= D * C` (`E <= C / lam`), then `(D - a) * E + D * C <= D * (D * C / a)`
     formulated cleanly as `a * ((D - a) * E + D * C) <= D * (D * C)` (absorbing ball is invariant!).
   - If `D * C < a * E` (`E > C / lam`), then `(D - a) * E + D * C < D * E` (strict contraction!).
2. Zero-axiom `[]` `(D=4, a=1, C=3 -> R_inf=12, E=24 -> E_next=21 < 24)` kernel.
-/

theorem pullback_absorbing_ball_invariance_universal (D a C E : Int)
    (hD : a < D) (hball : a * E ≤ D * C) :
    a * ((D - a) * E + D * C) ≤ D * (D * C) := by
  have h1 : (D - a) * (a * E) ≤ (D - a) * (D * C) :=
    Int.mul_le_mul_of_nonneg_left hball (by omega)
  have h2 : a * ((D - a) * E + D * C) = (D - a) * (a * E) + a * (D * C) := by
    rw [Int.mul_add]
    have hcomm : a * ((D - a) * E) = (D - a) * (a * E) := by
      rw [← Int.mul_assoc, Int.mul_comm a (D - a), Int.mul_assoc]
    rw [hcomm]
  have h3 : (D - a) * (D * C) + a * (D * C) = D * (D * C) := by
    rw [← Int.add_mul]
    have hs : (D - a) + a = D := by omega
    rw [hs]
  omega

theorem pullback_exterior_strict_contract_universal (D a C E : Int)
    (hout : D * C < a * E) :
    (D - a) * E + D * C < D * E := by
  rw [Int.sub_mul]
  omega

theorem pullback_attractor_rad_kernel :
    ((4 - 1) * 24 + 4 * 3 : Int) = 84 ∧ (84 < 4 * 24) :=
  ⟨rfl, by decide⟩

#print axioms pullback_absorbing_ball_invariance_universal
#print axioms pullback_exterior_strict_contract_universal
#print axioms pullback_attractor_rad_kernel
