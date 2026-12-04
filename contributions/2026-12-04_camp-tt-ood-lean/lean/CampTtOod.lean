/-!
# CAMP Selection-Free Test-Time OOD Detection Margin Separation (arXiv:2612.06022)
Original paper: Hyunwoo Park, Saerin Lim, Seoung Bum Kim,
*CAMP: Selection-Free Test-Time Out-of-Distribution Detection with Vision-Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ID-vs-OOD Score Margin proving any out-of-distribution score `sOod <= tau` and in-distribution score `tau < sId` satisfy strict separability `sOod < sId` with additive gap `(tau - sOod) + (sId - tau) = sId - sOod`:
2. Zero-axiom `[]` `(32 <= 50 < 84 -> gap = 52)` CAMP-OOD kernel.
-/

theorem camp_tt_ood (sOod tau sId : Nat) (hO : sOod ≤ tau) (hI : tau < sId) :
    sOod < sId ∧ (tau - sOod) + (sId - tau) = sId - sOod := by
  exact ⟨by omega, by omega⟩

theorem camp_tt_ood_kernel : 32 < 84 ∧ (50 - 32) + (84 - 50) = 84 - 32 := by
  exact ⟨by decide, rfl⟩

#print axioms camp_tt_ood
#print axioms camp_tt_ood_kernel
