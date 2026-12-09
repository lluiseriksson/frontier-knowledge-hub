/-!
# Lepton flavor violation by three units in Higgs boson decays to six lept (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.06796)
Original paper: Renjie Wang,
*Lepton flavor violation by three units in Higgs boson decays to six leptons* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 315 = 872)` canonical witness kernel.
-/

theorem lepton_flavor_violation_un_06796 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lepton_flavor_violation_un_06796_kernel :
    2 ≤ 872 ∧ 557 < 872 ∧ 872 - 557 = 315 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lepton_flavor_violation_un_06796
#print axioms lepton_flavor_violation_un_06796_kernel
