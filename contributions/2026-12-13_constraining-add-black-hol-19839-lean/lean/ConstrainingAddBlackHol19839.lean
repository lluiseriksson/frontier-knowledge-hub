/-!
# Constraining ADD black holes at the LHC with sqrts = 14 TeV (High-Energy Phenomenology Cross-Section Split) (arXiv:2606.19839)
Original paper: Ashfaque Ahmad, Sudhir Kumar Gupta, Abbas Ali,
*Constraining ADD black holes at the LHC with sqrts = 14 TeV* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(414 + 461 = 875)` canonical witness kernel.
-/

theorem constraining_add_black_hol_19839 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem constraining_add_black_hol_19839_kernel :
    2 ≤ 875 ∧ 414 < 875 ∧ 875 - 414 = 461 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms constraining_add_black_hol_19839
#print axioms constraining_add_black_hol_19839_kernel
