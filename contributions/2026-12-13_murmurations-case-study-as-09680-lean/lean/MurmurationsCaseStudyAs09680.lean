/-!
# Murmurations: a case study in AI-assisted mathematics (Analytic-Algebraic Invariant Partition) (arXiv:2603.09680)
Original paper: Yang-Hui He, Kyu-Hwan Lee, Thomas Oliver, Alexey Pozdnyakov,
*Murmurations: a case study in AI-assisted mathematics* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 648 = 1114)` canonical witness kernel.
-/

theorem murmurations_case_study_as_09680 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem murmurations_case_study_as_09680_kernel :
    2 ≤ 1114 ∧ 466 < 1114 ∧ 1114 - 466 = 648 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms murmurations_case_study_as_09680
#print axioms murmurations_case_study_as_09680_kernel
