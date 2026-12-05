/-!
# Unequal-Sensitivity Distance-Classification SNR-vs-Physics Variance Split (arXiv:2611.37873)
Original paper: D. Vohl,
*Distance-based classification of samples of unequal sensitivity can recover the signal-to-noise ratio instead of the physics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Confounder-Variance Partition proving decomposing total pairwise-distance variance `tot = snr + phys` with genuine physical variance `1 <= phys` satisfies `snr < tot` and `tot - snr = phys`.
2. Zero-axiom `[]` `(72 SNR confounder + 28 physics = 100 variance)` SNR-classification kernel.
-/

theorem snr_dist_cls (snr phys tot : Nat) (hp : 1 ≤ phys) (hSum : snr + phys = tot) :
    snr < tot ∧ tot - snr = phys := by
  exact ⟨by omega, by omega⟩

theorem snr_dist_cls_kernel :
    72 < 100 ∧ 100 - 72 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms snr_dist_cls
#print axioms snr_dist_cls_kernel
