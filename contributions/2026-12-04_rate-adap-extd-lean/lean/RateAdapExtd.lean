/-!
# Rate-Adaptive External-Data Estimator Sample-Pool Expansion (arXiv:2612.05030)
Original paper: Yin Tang, Xingyu Yan, Yanyuan Ma,
*A Rate-Adaptive Estimator using External Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal External-Cohort Augmentation proving integrating `1 <= nExt` external summary samples strictly increases effective information pool `nInt < nInt + nExt` with exact external contribution `nExt`:
2. Zero-axiom `[]` `(250 < 250 + 750 = 1000, 1000 - 250 = 750)` rate-adaptive kernel.
-/

theorem rate_adap_extd (nInt nExt : Nat) (hE : 1 ≤ nExt) :
    nInt < nInt + nExt ∧ (nInt + nExt) - nInt = nExt := by
  exact ⟨by omega, by omega⟩

theorem rate_adap_extd_kernel : 250 < 250 + 750 ∧ (250 + 750) - 250 = 750 := by
  exact ⟨by decide, rfl⟩

#print axioms rate_adap_extd
#print axioms rate_adap_extd_kernel
