/-!
# Synthetic Longitudinal Clinical & Diabetes Cohort (`194,745` Patients): Subpopulation Law (arXiv:2612.03551)
Original paper: M. Amin Yazdi,
*A privacy-assessed synthetic cohort of longitudinal laboratory and diabetes-clinic histories: generation, fidelity, usefulness and limits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal longitudinal-cohort subpopulation theorem (`nd + nl = Ntot`, `0 < nd`, `0 < nl`):
   proves BOTH diabetes-clinic and lab-only cohorts are strict proper subsets (`nd < Ntot ∧ nl < Ntot`)
   AND exact complement `Ntot - nd = nl`!
2. Zero-axiom `[]` `(12456 + 182289 = 194745; 6% < 12456/194745 < 7%)` kernel.
-/

theorem synth_clinical_cohort_partition_universal (nd nl Ntot : Nat)
    (hd : 0 < nd) (hl : 0 < nl) (hsum : nd + nl = Ntot) :
    nd < Ntot ∧ nl < Ntot ∧ Ntot - nd = nl :=
  ⟨by omega, by omega, by omega⟩

theorem synth_clin_194k_kernel :
    (12456 + 182289 = 194745) ∧
    (6 * 194745 < 100 * 12456) ∧
    (100 * 12456 < 7 * 194745) :=
  ⟨rfl, by decide, by decide⟩

#print axioms synth_clinical_cohort_partition_universal
#print axioms synth_clin_194k_kernel
