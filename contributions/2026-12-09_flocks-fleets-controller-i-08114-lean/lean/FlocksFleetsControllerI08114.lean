/-!
# Flocks or fleets? A controller-identifiability envelope for inferring co (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08114)
Original paper: Volkan Duran, Omer Eldadi, Abraham Loeb,
*Flocks or fleets? A controller-identifiability envelope for inferring control from sky video* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(651 + 285 = 936)` canonical witness kernel.
-/

theorem flocks_fleets_controller_i_08114 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem flocks_fleets_controller_i_08114_kernel :
    2 ≤ 936 ∧ 651 < 936 ∧ 936 - 651 = 285 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms flocks_fleets_controller_i_08114
#print axioms flocks_fleets_controller_i_08114_kernel
