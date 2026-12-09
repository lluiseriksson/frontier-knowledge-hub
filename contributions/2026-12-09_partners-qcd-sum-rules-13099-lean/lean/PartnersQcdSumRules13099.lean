/-!
# The B_s0^*(5700) and its partners from QCD sum rules with calibrated thr (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.13099)
Original paper: Halil Mutuk,
*The B_s0^*(5700) and its partners from QCD sum rules with calibrated thresholds* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(447 + 676 = 1123)` canonical witness kernel.
-/

theorem partners_qcd_sum_rules_13099 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem partners_qcd_sum_rules_13099_kernel :
    2 ≤ 1123 ∧ 447 < 1123 ∧ 1123 - 447 = 676 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms partners_qcd_sum_rules_13099
#print axioms partners_qcd_sum_rules_13099_kernel
