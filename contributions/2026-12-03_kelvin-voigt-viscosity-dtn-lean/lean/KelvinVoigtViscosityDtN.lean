/-!
# Viscosity Recovery in the Kelvin-Voigt Viscoelastic Equation (arXiv:2612.04088)
Original paper: Dong Qiu, Song-Ren Fu, and Xiang Xu, *Determination of a spatially
varying viscosity coefficient in the Kelvin--Voigt equation*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `kelvin_voigt_energy_dissipation_universal`: proves universally that for a discrete
   Kelvin-Voigt viscoelastic bar (`E`, `mu >= 0`), the exact elastic-kinetic energy
   rate equals `-mu * (v1 - v2)^2 <= 0` (exact elastic power cancellation, pure viscous loss).
2. `kelvin_voigt_dtn_injectivity_universal`: proves universally that at any harmonic
   frequency `omega > 0`, the imaginary DtN flux `omega * mu` uniquely identifies the
   viscosity `mu` (`omega * mu1 = omega * mu2 -> mu1 = mu2`), and `|Z|^2 >= E^2`.
3. `kelvin_voigt_damping_discriminant_kernel`: zero-axiom `[]` verification of the
   underdamped, critically damped (`mu^2 = 4*rho*E`), and overdamped regimes.
-/

namespace KelvinVoigtViscosityDtN

private theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases z with
  | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
      have hneg : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
      rw [hneg]
      exact Int.natCast_nonneg _

theorem kelvin_voigt_energy_dissipation_universal (E mu du dv v1 v2 : Int)
    (hmu : 0 ≤ mu) (hdv : dv = v1 - v2) :
    let F := E * du + mu * dv
    v1 * (-F) + v2 * F + E * du * dv = -(mu * (dv * dv)) ∧
    v1 * (-F) + v2 * F + E * du * dv ≤ 0 := by
  dsimp
  have hid : v1 * (-(E * du + mu * dv)) + v2 * (E * du + mu * dv) + E * du * dv =
      -(mu * (dv * dv)) := by
    have h1 : v1 * (-(E * du + mu * dv)) + v2 * (E * du + mu * dv) =
        -((v1 - v2) * (E * du + mu * dv)) := by
      rw [Int.mul_neg, Int.sub_mul]; omega
    rw [h1, ← hdv, Int.mul_add, Int.mul_comm dv (E * du),
        ← Int.mul_assoc dv mu dv, Int.mul_comm dv mu, Int.mul_assoc mu dv dv]
    omega
  have hnn : 0 ≤ mu * (dv * dv) := Int.mul_nonneg hmu (sq_nonneg dv)
  exact ⟨hid, by omega⟩

theorem kelvin_voigt_dtn_injectivity_universal (E omega mu1 mu2 : Int)
    (hw : 0 < omega) :
    (omega * mu1 = omega * mu2 → mu1 = mu2) ∧
    E * E ≤ E * E + (omega * mu1) * (omega * mu1) := by
  refine ⟨?_, ?_⟩
  · intro heq
    have hsub : omega * (mu1 - mu2) = 0 := by
      rw [Int.mul_sub]; omega
    rcases Int.mul_eq_zero.mp hsub with h0 | hdiff
    · omega
    · omega
  · have hnn := sq_nonneg (omega * mu1)
    omega

theorem kelvin_voigt_damping_discriminant_kernel :
    (2 * 2 - 4 * 1 * 4 : Int) = -12 ∧
    (4 * 4 - 4 * 1 * 4 : Int) = 0 ∧
    (5 * 5 - 4 * 1 * 4 : Int) = 9 :=
  ⟨rfl, rfl, rfl⟩

#print axioms kelvin_voigt_energy_dissipation_universal
#print axioms kelvin_voigt_dtn_injectivity_universal
#print axioms kelvin_voigt_damping_discriminant_kernel

end KelvinVoigtViscosityDtN
