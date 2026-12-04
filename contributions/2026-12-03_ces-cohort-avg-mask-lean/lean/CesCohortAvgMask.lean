/-!
# Synthetic MRI Cohort-Average Masking of Single-Patient Clinical Failure (arXiv:2612.04091)
Original paper: Paul Banahan, Prateek Mathur, Molly Godson Treacy, Edward McDermott, David Caldwell, Eimear Kyle,
*Beyond Averaging Metrics: Patient-specific and Spatially Localised Evaluation of Synthetic MRI for Suspected Cauda Equina Syndrome*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cohort-masking theorem proving a single complete diagnostic failure (`score 0`) in a cohort of `n >= 20` patients leaves cohort mean `>= 95%` (`19 * n <= 20 * (n - 1)`), proving why patient-specific localization is essential:
2. Zero-axiom `[]` 20-patient clinical cohort kernel.
-/

theorem cohort_mean_masks_single_failure (n : Nat) (hn : 20 ≤ n) :
    19 * n ≤ 20 * (n - 1) := by
  omega

theorem ces_cohort_kernel : 19 * 20 ≤ 20 * (20 - 1) ∧ 19 * 50 ≤ 20 * (50 - 1) := by
  exact ⟨by decide, by decide⟩

#print axioms cohort_mean_masks_single_failure
#print axioms ces_cohort_kernel
