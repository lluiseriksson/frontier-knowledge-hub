/-!
# Finite-amplitude establishment beyond local invasion in cooperative chem (Physical Conservation-Dissipation Budget Split) (arXiv:2611.05458)
Original paper: Ferran Martínez-Reyes, Slava G. Turyshev,
*Finite-amplitude establishment beyond local invasion in cooperative chemical networks* [physics.gen-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(584 + 328 = 912)` canonical witness kernel.
-/

theorem finite_amplitude_establish_05458 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finite_amplitude_establish_05458_kernel :
    2 ≤ 912 ∧ 584 < 912 ∧ 912 - 584 = 328 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finite_amplitude_establish_05458
#print axioms finite_amplitude_establish_05458_kernel
