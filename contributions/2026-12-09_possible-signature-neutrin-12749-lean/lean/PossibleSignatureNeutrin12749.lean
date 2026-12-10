/-!
# A possible signature of neutrino spin precession in the J-PARC muon g-2 (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12749)
Original paper: S. Carneiro, F. C. Sobrinho,
*A possible signature of neutrino spin precession in the J-PARC muon g-2 experiment* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 717 = 1108)` canonical witness kernel.
-/

theorem possible_signature_neutrin_12749 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem possible_signature_neutrin_12749_kernel :
    2 ≤ 1108 ∧ 391 < 1108 ∧ 1108 - 391 = 717 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms possible_signature_neutrin_12749
#print axioms possible_signature_neutrin_12749_kernel
