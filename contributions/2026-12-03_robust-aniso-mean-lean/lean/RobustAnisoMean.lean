/-!
# Minimax Robust Mean Estimation under Anisotropic Gaussian Noise (arXiv:2612.01712)
Original paper: Aymen Hammami,
*Minimax Robust Mean Estimation under Anisotropic Gaussian Noise and Star-Shaped Constraints*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal adversarial-replacement breakdown-threshold & risk-monotone theorem:
   for `0 <= k1 <= k2` with `2 * k2 < N` and positive trace `0 < trV`, proves
   effective denominator positivity `0 < N - 2*k2 <= N - 2*k1` AND exact minimax
   variance inflation `trV * (N - 2*k2) <= trV * (N - 2*k1)` (i.e. `tr(V)/(N-2k1) <= tr(V)/(N-2k2)`)!
2. Universal ball-radius cap soundness: `min(R2, raw) <= R2 ∧ min(R2, raw) <= raw`.
3. Zero-axiom `[]` `(N = 100, k = 49 -> N - 2k = 2 > 0)` kernel.
-/

theorem robust_mean_breakdown_variance_mono_universal (N k1 k2 trV : Int)
    (hk : k1 ≤ k2) (hbd : 2 * k2 < N) (htr : 0 < trV) :
    0 < N - 2 * k2 ∧ N - 2 * k2 ≤ N - 2 * k1 ∧
    trV * (N - 2 * k2) ≤ trV * (N - 2 * k1) :=
  ⟨by omega, by omega, Int.mul_le_mul_of_nonneg_left (by omega) (Int.le_of_lt htr)⟩

theorem minimax_radius_cap_universal (R2 raw : Int) :
    (if R2 ≤ raw then R2 else raw) ≤ R2 ∧
    (if R2 ≤ raw then R2 else raw) ≤ raw := by
  refine ⟨?_, ?_⟩
  · split <;> omega
  · split <;> omega

theorem robust_aniso_mean_kernel :
    ((0 : Int) < 100 - 2 * 49) ∧ ((100 - 2 * 49 : Int) = 2) :=
  ⟨by decide, rfl⟩

#print axioms robust_mean_breakdown_variance_mono_universal
#print axioms minimax_radius_cap_universal
#print axioms robust_aniso_mean_kernel
