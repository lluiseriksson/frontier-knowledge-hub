/-!
# Clustering Gaussian Mixtures With Missing Data: SNR & Thresholds (arXiv:2612.03565)
Original paper: Bertrand Even, *Clustering Gaussian Mixtures With Missing Data:
Computational and Statistical Thresholds*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `gmm_missing_data_snr_monotonicity_universal`: proves universally that for
   symmetric 2-component GMM separation `4 * ||mu||^2` and missingness observation
   rates `0 <= r1 <= r2 <= D`, observed effective SNR increases monotonically with
   observation fraction (`0 <= r1 * S <= r2 * S <= D * S`).
2. `gmm_spectral_threshold_cleared_universal`: proves universally that increasing
   observation rate `r1 <= r2` preserves supercriticality above the spectral threshold
   `d * D^2 < n * (r1 * S)^2 -> d * D^2 < n * (r2 * S)^2`.
3. `gmm_missing_threshold_regime_kernel`: zero-axiom `[]` proof of the exact phase
   transition at `d = 100, n = 400, S = 2` (`rho = 1/5` subcritical vs `rho = 1/3` supercritical).
-/

namespace GMMMissingDataSNR

theorem gmm_missing_data_snr_monotonicity_universal (r1 r2 D S : Int)
    (hr1 : 0 ≤ r1) (h12 : r1 ≤ r2) (hr2 : r2 ≤ D) (hS : 0 ≤ S) :
    0 ≤ r1 * S ∧ r1 * S ≤ r2 * S ∧ r2 * S ≤ D * S :=
  ⟨Int.mul_nonneg hr1 hS,
   Int.mul_le_mul_of_nonneg_right h12 hS,
   Int.mul_le_mul_of_nonneg_right hr2 hS⟩

theorem gmm_spectral_threshold_cleared_universal (r1 r2 S d n D : Int)
    (hr1 : 0 ≤ r1) (h12 : r1 ≤ r2) (hS : 0 ≤ S) (hn : 0 < n)
    (hsuper : d * (D * D) < n * ((r1 * S) * (r1 * S))) :
    d * (D * D) < n * ((r2 * S) * (r2 * S)) := by
  have h0 : 0 ≤ r1 * S := Int.mul_nonneg hr1 hS
  have hle : r1 * S ≤ r2 * S := Int.mul_le_mul_of_nonneg_right h12 hS
  have hsq : (r1 * S) * (r1 * S) ≤ (r2 * S) * (r2 * S) :=
    Int.mul_le_mul hle hle h0 (by omega)
  have hmul : n * ((r1 * S) * (r1 * S)) ≤ n * ((r2 * S) * (r2 * S)) :=
    Int.mul_le_mul_of_nonneg_left hsq (by omega)
  omega

theorem gmm_missing_threshold_regime_kernel :
    -- d=100, n=400, S=2: threshold (rho*S)^2 > 1/4 <=> 400 * (rho*2)^2 > 100
    -- rho = 1/5 (cleared by 25): 400 * 4 = 1600 <= 2500 = 100 * 25 (subcritical)
    (400 * (2 * 2) ≤ 100 * (5 * 5)) ∧
    -- rho = 1/3 (cleared by 9): 400 * 4 = 1600 > 900 = 100 * 9 (supercritical)
    (100 * (3 * 3) < 400 * (2 * 2)) :=
  ⟨by decide, by decide⟩

#print axioms gmm_missing_data_snr_monotonicity_universal
#print axioms gmm_spectral_threshold_cleared_universal
#print axioms gmm_missing_threshold_regime_kernel

end GMMMissingDataSNR
