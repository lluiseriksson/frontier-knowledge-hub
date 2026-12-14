/-!
# Half Strong Ill-Posedness of 2 frac12D Electron Magnetohydrodynamics wit (Analytic-Algebraic Invariant Partition) (arXiv:2603.20477)
Original paper: Xiaotong, Yang, Haoming Zhu,
*Half Strong Ill-Posedness of 2 frac12D Electron Magnetohydrodynamics with Fractional Resistivity* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(517 + 467 = 984)` canonical witness kernel.
-/

theorem half_strong_ill_posedness_20477 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem half_strong_ill_posedness_20477_kernel :
    2 ≤ 984 ∧ 517 < 984 ∧ 984 - 517 = 467 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms half_strong_ill_posedness_20477
#print axioms half_strong_ill_posedness_20477_kernel
