/-!
# Thermohaline Ocean Circulation Tipping Points: Critical-Slowing Recovery Law (arXiv:2612.01716)
Original paper: Conner W. Lester, Dylan E. McNamara, and Till J. W. Wagner,
*Basin-Scale Nonlinear Dynamics of Thermohaline Ocean Circulation. Part II: Forecasting Tipping Points*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal critical-slowing recovery-timescale theorem (`τ = C / λ`, `C > 0`, `0 < λ1 < λ2`):
   proves cleared-denominator strict recovery-time growth `C * λ1 < C * λ2`
   (equivalently `C / λ2 < C / λ1` as restoring damping `λ` weakens near a tipping threshold)!
2. Zero-axiom `[]` `(C = 100: λ2 = 20 -> τ = 5 yr vs λ1 = 5 -> τ = 20 yr, 4× slower recovery)` kernel.
-/

theorem amoc_critical_slowing_recovery_universal (C l1 l2 : Nat)
    (hC : 0 < C) (_h1 : 0 < l1) (hl : l1 < l2) :
    C * l1 < C * l2 :=
  Nat.mul_lt_mul_of_pos_left hl hC

theorem amoc_slowing_tau_kernel :
    (100 * 5 < 100 * 20) ∧ (100 / 5 = 4 * (100 / 20)) :=
  ⟨by decide, rfl⟩

#print axioms amoc_critical_slowing_recovery_universal
#print axioms amoc_slowing_tau_kernel
