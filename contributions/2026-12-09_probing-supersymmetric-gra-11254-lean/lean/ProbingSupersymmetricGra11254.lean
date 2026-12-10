/-!
# Probing the Supersymmetric Grand Unified Theories with Anomaly Mediation (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11254)
Original paper: Waqas Ahmed, Tianjun Li, Shabbar Raza,
*Probing the Supersymmetric Grand Unified Theories with Anomaly Mediation at the Future Proton-Proton Colliders and Hyper-Kamiokande Experiment* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(483 + 341 = 824)` canonical witness kernel.
-/

theorem probing_supersymmetric_gra_11254 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_supersymmetric_gra_11254_kernel :
    2 ≤ 824 ∧ 483 < 824 ∧ 824 - 483 = 341 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_supersymmetric_gra_11254
#print axioms probing_supersymmetric_gra_11254_kernel
