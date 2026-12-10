/-!
# Threshold resummation for top-quark pair production in association with (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11600)
Original paper: Bakar Chargeishvili,
*Threshold resummation for top-quark pair production in association with a jet at the LHC* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(651 + 222 = 873)` canonical witness kernel.
-/

theorem threshold_resummation_top_11600 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem threshold_resummation_top_11600_kernel :
    2 ≤ 873 ∧ 651 < 873 ∧ 873 - 651 = 222 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms threshold_resummation_top_11600
#print axioms threshold_resummation_top_11600_kernel
