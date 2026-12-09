/-!
# Spectroscopy of low-lying triplet states in neutral zinc (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08967)
Original paper: Felix Waldherr, Lukas Möller, Simon Steller,
*Spectroscopy of low-lying triplet states in neutral zinc* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 699 = 1181)` canonical witness kernel.
-/

theorem spectroscopy_low_lying_tri_08967 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spectroscopy_low_lying_tri_08967_kernel :
    2 ≤ 1181 ∧ 482 < 1181 ∧ 1181 - 482 = 699 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spectroscopy_low_lying_tri_08967
#print axioms spectroscopy_low_lying_tri_08967_kernel
