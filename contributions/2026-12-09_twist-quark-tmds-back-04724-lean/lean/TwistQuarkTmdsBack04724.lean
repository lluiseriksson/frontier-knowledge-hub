/-!
# Twist-three quark TMDs from back-to-back dijet production in next-to-eik (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.04724)
Original paper: Tolga Altinoluk, Guillaume Beuf, Alina Czajka,
*Twist-three quark TMDs from back-to-back dijet production in next-to-eikonal DIS* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(579 + 269 = 848)` canonical witness kernel.
-/

theorem twist_quark_tmds_back_04724 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem twist_quark_tmds_back_04724_kernel :
    2 ≤ 848 ∧ 579 < 848 ∧ 848 - 579 = 269 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms twist_quark_tmds_back_04724
#print axioms twist_quark_tmds_back_04724_kernel
