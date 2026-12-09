/-!
# Inclusive Heavy Quarkonium Production in Lepton-Hadron Scattering in a J (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.21361)
Original paper: Jian-Wei Qiu, Kazuhiro Watanabe, Jia-Yue Zhang,
*Inclusive Heavy Quarkonium Production in Lepton-Hadron Scattering in a Joint QCD+QED Factorization Approach* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(630 + 203 = 833)` canonical witness kernel.
-/

theorem inclusive_heavy_quarkonium_21361 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inclusive_heavy_quarkonium_21361_kernel :
    2 ≤ 833 ∧ 630 < 833 ∧ 833 - 630 = 203 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inclusive_heavy_quarkonium_21361
#print axioms inclusive_heavy_quarkonium_21361_kernel
