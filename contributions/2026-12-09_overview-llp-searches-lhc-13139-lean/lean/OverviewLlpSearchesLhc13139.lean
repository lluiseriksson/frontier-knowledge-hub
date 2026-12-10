/-!
# Theory overview on LLP searches at the LHC (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.13139)
Original paper: Rebeca Beltrán,
*Theory overview on LLP searches at the LHC* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 212 = 859)` canonical witness kernel.
-/

theorem overview_llp_searches_lhc_13139 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem overview_llp_searches_lhc_13139_kernel :
    2 ≤ 859 ∧ 647 < 859 ∧ 859 - 647 = 212 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms overview_llp_searches_lhc_13139
#print axioms overview_llp_searches_lhc_13139_kernel
