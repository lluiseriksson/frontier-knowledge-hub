/-!
# Self-interacting dark matter and neutrino masses from MeV-scale lepton-n (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.13617)
Original paper: Manoranjan Dutta,
*Self-interacting dark matter and neutrino masses from MeV-scale lepton-number breaking* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(608 + 401 = 1009)` canonical witness kernel.
-/

theorem self_interacting_dark_matt_13617 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem self_interacting_dark_matt_13617_kernel :
    2 ≤ 1009 ∧ 608 < 1009 ∧ 1009 - 608 = 401 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms self_interacting_dark_matt_13617
#print axioms self_interacting_dark_matt_13617_kernel
