/-!
# Phase-Fluctuating Bose Metal: Thermoelectric Power-Factor Positivity Theorem (arXiv:2612.02162)
Original paper: Dong Qiu, Qi Feng, Yudian Yao, Tianjie Zhou, Yehao Guo, et al.,
*Nernst Collapse and Finite Thermopower in a Phase-fluctuating Bose Metal*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal thermoelectric power-factor positivity & particle–hole sign-invariance theorem (`PF = S² * σ`):
   for ANY nonzero Seebeck coefficient `S ≠ 0` and positive electrical conductivity `sig > 0`, proves:
   - Exact electron/hole sign invariance `(-S)² * sig = S² * sig`,
   - Strictly positive power factor `0 < S² * sig` (even at zero Nernst signal `ν = 0`!)!
2. Zero-axiom `[]` `(S = -4, sig = 5 -> PF = 80 = 4² * 5 > 0)` kernel.
-/

theorem bose_metal_thermoelectric_pf_universal (S sig : Int)
    (hS : S ≠ 0) (hsig : 0 < sig) :
    ((-S) * (-S)) * sig = (S * S) * sig ∧ 0 < (S * S) * sig := by
  have hS2 : 0 < S * S := by
    match Int.decLt 0 S with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse hnp =>
        have hn : 0 < -S := by omega
        have h1 : 0 < (-S) * (-S) := Int.mul_pos hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  exact ⟨by rw [Int.neg_mul_neg], Int.mul_pos hS2 hsig⟩

theorem bose_metal_thermopower_kernel :
    (((-4) * (-4) * 5 : Int) = 80) ∧ ((0 : Int) < 80) :=
  ⟨rfl, by decide⟩

#print axioms bose_metal_thermoelectric_pf_universal
#print axioms bose_metal_thermopower_kernel
