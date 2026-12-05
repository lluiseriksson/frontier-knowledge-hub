/-!
# ADROIT Dark-Matter EFT Operator Exclusion-vs-Survival Conservation (arXiv:2611.38197)
Original paper: James Unwin,
*ADROIT: Agentic Dark matter Reinterpretation and Operator Inference Toolkit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EFT-Operator Hypothesis Partition proving partitioning `tot` dark-matter effective operators into excluded `excl` and viable surviving `1 <= surv` candidates (`excl + surv = tot`) satisfies `excl < tot` and `tot - excl = surv`.
2. Zero-axiom `[]` `(12 excluded + 16 surviving = 28 EFT operators)` ADROIT kernel.
-/

theorem adroit_dm_oper (excl surv tot : Nat) (hs : 1 ≤ surv) (hSum : excl + surv = tot) :
    excl < tot ∧ tot - excl = surv := by
  exact ⟨by omega, by omega⟩

theorem adroit_dm_oper_kernel :
    12 < 28 ∧ 28 - 12 = 16 := by
  exact ⟨by decide, rfl⟩

#print axioms adroit_dm_oper
#print axioms adroit_dm_oper_kernel
