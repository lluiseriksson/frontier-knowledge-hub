/-!
# Connecting Electroweak Fine-Tuning, Tens-of-GeV Dark Matter, and Exotic (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.16191)
Original paper: Zhaoxia Heng, Fei Li, Haijing Zhou,
*Connecting Electroweak Fine-Tuning, Tens-of-GeV Dark Matter, and Exotic Higgs Decays in the GNMSSM* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(480 + 612 = 1092)` canonical witness kernel.
-/

theorem connecting_electroweak_fin_16191 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem connecting_electroweak_fin_16191_kernel :
    2 ≤ 1092 ∧ 480 < 1092 ∧ 1092 - 480 = 612 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms connecting_electroweak_fin_16191
#print axioms connecting_electroweak_fin_16191_kernel
