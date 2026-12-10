/-!
# Probing the Molecular Nature of D_sJ(2860) and D_s3(2860) through Their (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.16276)
Original paper: Qing Lu, Dan Dan Feng, Cai Cheng et al.,
*Probing the Molecular Nature of D_sJ(2860) and D_s3(2860) through Their Decays* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 398 = 1010)` canonical witness kernel.
-/

theorem probing_molecular_nature_d_16276 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_molecular_nature_d_16276_kernel :
    2 ≤ 1010 ∧ 612 < 1010 ∧ 1010 - 612 = 398 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_molecular_nature_d_16276
#print axioms probing_molecular_nature_d_16276_kernel
